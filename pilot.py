import re, os, subprocess, time, sqlite3, uuid, argparse
from pathlib import Path
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    SimpleSpanProcessor,
    SpanExporter,
    SpanExportResult,
)


def check_cli(data):
    lines = [x.strip() for x in data.splitlines()]
    if "URL: https://mcp.posthog.com/mcp" not in lines:
        return "unknown"
    if "Status: ✔ Connected" in lines:
        return "verified"
    return "blocked" if "Status: ! Needs authentication" in lines else "unknown"


def valid_host(host):
    return bool(re.fullmatch(r"(?i)[a-z0-9][a-z0-9.-]*\.[a-z]{2,63}", host))


def web(code, version, body, target, marker):
    if code != "200" or not version or not marker or marker not in body:
        return "unknown"
    return "verified" if version == "cloudflare:" + target else "different"


def change(previous, state, now):
    if not previous or not 0 <= now - previous[1] <= 1800:
        return "baseline"
    if previous[0] == state:
        return "same"
    if previous[0] == "verified":
        return "review"
    if state == "verified" and previous[0] == "blocked":
        return "recheck"
    return "changed"


class Local(SpanExporter):
    def __init__(self, db):
        self.db = db
        db.execute(
            "CREATE TABLE IF NOT EXISTS events (task TEXT, attempt TEXT UNIQUE, ts INTEGER, state TEXT, delta TEXT, ms INTEGER)"
        )

    def export(self, spans):
        with self.db as db:
            if not db.in_transaction:
                db.execute("BEGIN IMMEDIATE")
            now = int(time.time())
            db.execute("delete from events where ts < ?", (now - 604800,))
            for s in spans:
                k = s.name
                state = s.attributes["state"]
                old = db.execute(
                    "select state,ts from events where task=? order by rowid desc limit 1",
                    (k,),
                ).fetchone()
                db.execute(
                    "insert into events values(?,?,?,?,?,?)",
                    (
                        k,
                        format(s.context.trace_id, "032x"),
                        now,
                        state,
                        change(old, state, now),
                        (s.end_time - s.start_time) // 1000000,
                    ),
                )
        return SpanExportResult.SUCCESS


def tracer(db):
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(Local(db)))
    return provider.get_tracer("local-check")


def measure(tr, key, probe):
    with tr.start_as_current_span(key, record_exception=False) as span:
        try:
            state = probe()
        except Exception:
            state = "unknown"
        span.set_attribute("state", state)
        return format(span.get_span_context().trace_id, "032x")


def command(*args):
    return subprocess.check_output(
        args,
        text=True,
        stderr=subprocess.DEVNULL,
        timeout=25,
        cwd=Path(__file__).resolve().parent,
        env=dict(os.environ, NO_COLOR="1"),
    )


def registry():
    s = command("hermes", "mcp", "list")
    if "MCP Servers:" not in s or "Transport" not in s:
        return "unknown"
    return "listed" if re.search(r"(?m)^\s*posthog\s+", s) else "unlisted"


def deployment(target, host, marker, header):
    s = command(
        "/usr/bin/curl", "-q", "-fsS", "--max-time", "15", "-D", "-", f"https://{host}/"
    )
    head, _, body = s.partition("\n\n")
    version = re.search(rf"(?im)^{re.escape(header)}: *(\S+)", head)
    return web(head.split()[1], version[1] if version else None, body, target, marker)


def advice(key, state, delta):
    if delta == "review":
        return "Evidencia perdida: revisar sin repetir la operación."
    if delta == "recheck":
        return "Recuperación posible: revalidar alcance antes de retomar."
    return {
        (
            "01",
            "verified",
        ): "Claude Code conectado: no repetir login. Proyecto no validado.",
        ("01", "blocked"): "Claude Code requiere autenticación.",
        (
            "02",
            "unlisted",
        ): "PostHog no figura en el catálogo local. No heredar acceso de otro cliente.",
        ("02", "listed"): "Registro presente; acceso sin confirmar.",
        ("03", "different"): "Otra versión en portada. Revisar historial; no revertir.",
        (
            "03",
            "verified",
        ): "Versión y marcador de portada coinciden. No acredita otras rutas.",
    }.get((key, state), "Sin evidencia suficiente: revisar.")


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(
        description="Revisión puntual sin acciones externas de escritura"
    )
    parser.add_argument(
        "--version", type=uuid.UUID, help="Versión esperada de la portada pública"
    )
    parser.add_argument(
        "--minutes", choices=range(1, 31), type=int, default=1, metavar="1-30"
    )
    parser.add_argument("--host", default="")
    parser.add_argument("--header", default="x-web-version")
    parser.add_argument("--marker", default="")
    args = parser.parse_args()
    if args.version and not (
        valid_host(args.host)
        and args.marker.strip()
        and re.fullmatch("[A-Za-z0-9-]+", args.header)
    ):
        parser.error("Se requiere dominio, marcador y encabezado válido")
    root = Path.home() / "Aprendizaje-privado" / "desbloqueos"
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    db = sqlite3.connect(root / "events.sqlite")
    tr = tracer(db)
    checks = {
        "01": lambda: check_cli(command("claude", "mcp", "get", "posthog")),
        "02": registry,
    }
    if args.version:
        checks[
            "03:"
            + str(
                uuid.uuid5(
                    uuid.NAMESPACE_URL,
                    repr((args.host, args.header, args.marker, str(args.version))),
                )
            )
        ] = lambda: deployment(str(args.version), args.host, args.marker, args.header)
    print("Solo lectura. Ctrl+C detiene. Pausa con Ctrl+Z; fg reanuda.", flush=True)
    for i in range(args.minutes):
        if i:
            time.sleep(60)
        for key, fn in checks.items():
            attempt = measure(tr, key, fn)
            row = db.execute(
                "select state,delta,ms from events where attempt=?", (attempt,)
            ).fetchone()
            if not row:
                raise RuntimeError("No se pudo verificar el registro local")
            print(key[:2], *row, advice(key[:2], row[0], row[1]), flush=True)
    db.close()


if __name__ == "__main__":
    main()
