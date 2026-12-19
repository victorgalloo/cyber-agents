import unittest
import pilot as p


class Test(unittest.TestCase):
    def test_limits(self):
        self.assertIn("no repetir", p.advice("01", "verified", "same"))
        self.assertIn("sin confirmar", p.advice("02", "listed", "same"))
        self.assertIn("revisar", p.advice("03", "different", "review"))
        self.assertIn("revalidar", p.advice("01", "verified", "recheck"))

    def test_storage(self):
        db = p.sqlite3.connect(":memory:")
        tr = p.tracer(db)
        for key in ["a", "b", "a"]:
            p.measure(tr, key, lambda: "verified")
        self.assertEqual(
            db.execute("select delta from events order by rowid").fetchall(),
            [("baseline",), ("baseline",), ("same",)],
        )
        db.execute("update events set ts=1")
        p.measure(tr, "b", lambda: "verified")
        self.assertEqual(db.execute("select count(*) from events").fetchone()[0], 1)

    def test_error(self):
        db = p.sqlite3.connect(":memory:")
        tr = p.tracer(db)
        p.measure(tr, "a", lambda: 1 / 0)
        self.assertEqual(
            db.execute("select state from events").fetchone()[0], "unknown"
        )

    def test_version(self):
        page = "200", "cloudflare:target", "Demo home"
        self.assertEqual(p.web(*page, "target", "Demo home"), "verified")
        self.assertEqual(p.web(*page, "old", "Demo home"), "different")
        self.assertNotEqual(
            p.web("200", page[1], "", "target", "Demo home"), "verified"
        )
        self.assertNotEqual(p.web("503", *page[1:], "target", "Demo home"), "verified")

    def test_stale(self):
        self.assertEqual(p.change(("blocked", 1), "verified", 9999), "baseline")

    def test_repeat(self):
        self.assertEqual(p.change(("verified", 10), "verified", 11), "same")

    def test_recovery(self):
        self.assertEqual(p.change(("blocked", 10), "verified", 11), "recheck")

    def test_revoked(self):
        self.assertEqual(p.change(("verified", 10), "unknown", 11), "review")

    def test_client(self):
        data = "Status: ✔ Connected\nURL: https://mcp.posthog.com/mcp"
        self.assertEqual(p.check_cli(data), "verified")
        self.assertEqual(p.check_cli(data.replace("posthog", "other")), "unknown")
        self.assertNotEqual(
            p.check_cli(data.replace("Connected", "Needs authentication")), "verified"
        )

    def test_target(self):
        self.assertTrue(p.valid_host("site.example"))
        for host in [
            "user:pass@example.org",
            "-x",
            "test.example/path",
            "test.example?token=abc",
        ]:
            self.assertFalse(p.valid_host(host))
