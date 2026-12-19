# Cyber Agents

### ¿Qué pasaría si cada vez que ayudas a tu inteligencia artificial, también le estuvieras enseñando a necesitarte menos?

6 meses de aprendizaje, investigación, prueba y error resumidos en 3 minutos de lectura.

Después de seis meses trabajando con agentes de inteligencia artificial, hay algo que me sigue frustrando.

Le dejo una tarea a Constanza, mi agente de IA, me pongo a trabajar en otra cosa y, cuando regreso, descubro que lleva rato esperando que le resuelva algo que ya le resolví ayer.

Lo que más me cuesta es volver a meterme en el problema. Tengo que recordar qué quería conseguir, revisar qué intentó, entender dónde se atoró y comprobar que ya puede continuar.

Para cuando termino, también perdí el hilo de lo que estaba haciendo yo.

Ahora imagina que tienes varios agentes trabajando al mismo tiempo. Puedes ponerlos a trabajar en paralelo, pero todos hacen fila para que los atiendas tú.

**Puedes escalar tu infraestructura de inteligencia artificial mucho más rápido de lo que puedes escalar tu atención.**

De ahí nace Cyber Agents, un proyecto open source para investigar cómo convertir la experiencia humana en conocimiento ejecutable, acumulativo y transferible entre agentes de inteligencia artificial.

## ¿Qué podemos aprender de la ciberseguridad?

Durante décadas, la industria de la ciberseguridad ha desarrollado herramientas para reconstruir acontecimientos, identificar cambios, descubrir patrones y entender cómo ocurrió un incidente.

Me interesa utilizar esas mismas capacidades para investigar algo diferente.

**¿Cómo consiguió una persona resolver una tarea que su inteligencia artificial no pudo terminar?**

Un ejemplo real: PostHog ya estaba conectado en Claude Code, pero Constanza seguía sin acceso.

Yo había solucionado un problema, pero no necesariamente el suyo.

Ese detalle cambia lo que vale la pena comprobar. La prueba que me interesa es si el agente puede realizar la operación que anteriormente fallaba.

La primera pieza que publiqué se llama Desbloqueos. Es un verificador local que compara el resultado de una misma comprobación antes y después de una intervención humana.

Es el primer paso para entender cuándo algo realmente se resolvió.

## De la observación al aprendizaje

Supongamos que actualicé una aplicación, corregí un permiso y reinicié un servicio. Después de eso, la tarea funcionó.

¿Qué tendría que hacer Constanza la próxima vez?

Si repite los tres pasos, quizá funcione. También podría ejecutar acciones completamente innecesarias.

Ahí está el verdadero reto técnico de Cyber Agents.

Combinar análisis forense digital, observabilidad, minería de procesos, aprendizaje por demostración y razonamiento basado en experiencias anteriores para que un agente pueda:

- Observar cómo resuelvo un problema.
- Comparar mis decisiones con sus intentos fallidos.
- Identificar qué acciones fueron relevantes.
- Comprobar sus hipótesis.
- Convertir el aprendizaje en una habilidad reutilizable.
- Aplicarla en situaciones similares.
- Evaluar y mejorar sus propios procedimientos.

Todo bajo permisos controlados, sin registrar contraseñas ni interceptar comunicaciones privadas.

**Un agente puede tener memoria infinita y seguir cometiendo los mismos errores. Recordar y aprender son capacidades diferentes.**

## ¿Por qué considero que esto es tan poderoso?

Porque cada intervención humana podría convertirse en un activo que genere valor durante mucho tiempo después de haber ocurrido.

Porque podríamos conservar experiencia independientemente del modelo de inteligencia artificial que utilicemos.

Porque una organización podría transformar parte del conocimiento adquirido durante años en procedimientos verificables y reutilizables.

Y porque existe una posibilidad que me entusiasma todavía más.

**Si consigo enseñarle algo a mi agente, ¿por qué tendrías que empezar desde cero para enseñárselo al tuyo?**

## La tecnología detrás de Cyber Agents

La primera implementación utiliza OpenTelemetry, SQLite y MCP.

La arquitectura que estoy desarrollando contempla integrar osquery, AWS CloudTrail, Cloudflare Audit Logs, Open Policy Agent, PM4Py, ActivityWatch, Temporal, Obsidian y GitHub.

Actualmente contribuyo a los proyectos open source Hermes Agent y Strands Agents de AWS. También cuento con el apoyo de AWS for Startups, PostHog y NVIDIA.

El primer componente ya está disponible bajo licencia MIT:

https://github.com/victorgalloo/cyber-agents

## Hacia una inteligencia colectiva

Quiero construir una biblioteca abierta de experiencias, habilidades y soluciones comprobadas que cualquier persona pueda utilizar, cuestionar, mejorar y compartir.

Que podamos compartir lo que aprendemos sin compartir nuestros datos privados.

Que cada persona que se incorpore pueda comenzar desde donde los demás terminamos.

Me interesa colaborar con desarrolladores, investigadores, emprendedores, especialistas en ciberseguridad y personas que estén experimentando con inteligencia artificial en problemas reales.

Quiero compartir tanto los resultados como los experimentos fallidos.

**Si consigo que mi agente aprenda de mí, puedo multiplicar mi capacidad individual. Si conseguimos que nuestros agentes compartan lo que hemos aprendido, podemos multiplicar nuestra capacidad colectiva.**

Esa es la ambición detrás de **Cyber Agents**.

Y es algo que quiero construir con muchas más personas.
