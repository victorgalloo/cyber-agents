# Cyber Agents

Proyecto open source para investigar cómo los agentes de IA pueden aprender de las intervenciones humanas. [Lee la presentación de Cyber Agents y cómo colaborar](CYBER-AGENTS.md).

## Desbloqueos · primer componente

¿Ya se resolvió el bloqueo o solo cambió algo? Verificador local de solo lectura para macOS. Compara señales del mismo control en una ventana de 30 minutos. No reintenta escrituras, no cierra tareas y no registra teclas ni tráfico privado.

## Inicio rápido

Con Python 3.12 y [uv](https://docs.astral.sh/uv/):

```sh
uv venv --python 3.12
uv pip install -r requirements.txt
.venv/bin/python -m unittest -v
./Revisar.command
```

- **01** consulta `claude mcp get posthog` y comprueba el endpoint oficial y el estado de conexión. No demuestra acceso a un proyecto.
- **02** busca PostHog en `hermes mcp list`. Registro no equivale a autenticación. Los clientes externos deben estar configurados y disponibles en PATH. Una consulta fallida devuelve `unknown`.
- **03** opcional: valida la portada pública de tu propio dominio por HTTPS, respuesta 200, marcador HTML y cabecera con valor `cloudflare:UUID`. Ejemplo de formato (sustituye los datos por los de tu despliegue):

```sh
./Revisar.command --host sitio.example --marker 'Inicio' --header x-web-version --version 00000000-0000-4000-8000-000000000000
```

Obtén el UUID del despliegue aprobado, no de la página a validar. Una versión diferente no indica por sí sola un fallo. No uses secretos en los parámetros.

## Sesiones y datos

`./Revisar.command --minutes 5` ejecuta cinco rondas con un minuto de espera entre rondas. Ctrl+Z pausa, `fg` reanuda y Ctrl+C detiene. Sin servicio de fondo. `baseline` establece referencia, `same` indica repetición, `review` pérdida de evidencia, `recheck` posible recuperación y `changed` otro cambio. Son reglas explícitas, no atribuciones de causa.

OpenTelemetry SDK registra en `~/Aprendizaje-privado/desbloqueos/events.sqlite` solo identificadores, fecha, duración, estado y transición. Borra registros de más de siete días en la siguiente ejecución. Sin exportación remota de trazas. Los clientes pueden contactar sus servicios. Elimina el archivo con la aplicación detenida para borrar el historial.

Licencia MIT. Los clientes externos no se redistribuyen.
