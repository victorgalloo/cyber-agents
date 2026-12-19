# Cyber Agents

![Cyber Agents](cyber-agents.png)

Después de seis meses trabajando con agentes de inteligencia artificial, hay algo que me sigue frustrando.

Le dejo una tarea a Constanza, mi agente de IA, me pongo a trabajar en otra cosa y, cuando regreso, descubro que lleva rato esperando que le resuelva algo que ya le resolví ayer. Puedes escalar tu infraestructura de inteligencia artificial mucho más rápido de lo que puedes escalar tu atención.

De ahí nace Cyber Agents, un proyecto open source para investigar cómo convertir la experiencia humana en conocimiento ejecutable, acumulativo y transferible entre agentes de inteligencia artificial. ¿Qué podemos aprender de la ciberseguridad?

Durante décadas, la industria de la ciberseguridad ha desarrollado herramientas para reconstruir acontecimientos, identificar cambios, descubrir patrones y entender cómo ocurrió un incidente. Ahí está el verdadero reto técnico de Cyber Agents.

Combinar análisis forense digital, observabilidad, minería de procesos, aprendizaje por demostración y razonamiento basado en experiencias anteriores para que un agente pueda:

Observar cómo resuelvo un problema.

Comparar mis decisiones con sus intentos fallidos.

Identificar qué acciones fueron relevantes.

Comprobar sus hipótesis.

Convertir el aprendizaje en una habilidad reutilizable.

Aplicarla en situaciones similares.

Evaluar y mejorar sus propios procedimientos.

Todo bajo permisos controlados, sin registrar contraseñas ni interceptar comunicaciones privadas. ¿Por qué considero que esto es tan poderoso?

Porque cada intervención humana podría convertirse en un activo que genere valor durante mucho tiempo después de haber ocurrido.

Porque podríamos conservar experiencia independientemente del modelo de inteligencia artificial que utilicemos.

Porque una organización podría transformar parte del conocimiento adquirido durante años en procedimientos verificables y reutilizables.

Y porque existe una posibilidad que me entusiasma todavía más.

Si consigo enseñarle algo a mi agente, ¿por qué tendrías que empezar desde cero para enseñárselo al tuyo? La tecnología detrás de Cyber Agents

La primera implementación utiliza OpenTelemetry, SQLite y MCP.

La arquitectura que estoy desarrollando contempla integrar osquery, AWS CloudTrail, Cloudflare Audit Logs, Open Policy Agent, PM4Py, ActivityWatch, Temporal, Obsidian y GitHub.

Actualmente contribuyo a los proyectos open source Hermes Agent y Strands Agents de AWS. También cuento con el apoyo de AWS for Startups, PostHog y NVIDIA.

El primer componente ya está disponible bajo licencia MIT: https://github.com/victorgalloo/cyber-agents Hacia una inteligencia colectiva

Quiero construir una biblioteca abierta de experiencias, habilidades y soluciones comprobadas que cualquier persona pueda utilizar, cuestionar, mejorar y compartir.

Que podamos compartir lo que aprendemos sin compartir nuestros datos privados.

Que cada persona que se incorpore pueda comenzar desde donde los demás terminamos.

Me interesa colaborar con desarrolladores, investigadores, emprendedores, especialistas en ciberseguridad y personas que estén experimentando con inteligencia artificial en problemas reales.

Quiero compartir tanto los resultados como los experimentos fallidos.

Si consigo que mi agente aprenda de mí, puedo multiplicar mi capacidad individual. Si conseguimos que nuestros agentes compartan lo que hemos aprendido, podemos multiplicar nuestra capacidad colectiva.

Esa es la ambición detrás de Cyber Agents.

Y es algo que quiero construir con muchas más personas.

#CyberAgents #ArtificialIntelligence #InteligenciaArtificial #AIAgents #AgenticAI #AutonomousAgents #MultiAgentSystems #OpenSource #OpenSourceAI #AIEngineering #MachineLearning #ContinualLearning #LearningFromDemonstration #HumanInTheLoop #ProcessMining #KnowledgeTransfer #CyberSecurity #DigitalForensics #Observability #OpenTelemetry #MCP #HermesAgent #NousResearch #StrandsAgents #AWS #AWSforStartups #NVIDIA #PostHog #Cloudflare #GitHub #OpenPolicyAgent #PM4Py #osquery #Temporal #BuildingInPublic #CollaborativeIntelligence #FutureOfWork #TechMexico #LATAMTech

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
