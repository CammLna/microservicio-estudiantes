# Microservicio Estudiantes - Evaluación Parcial 3 (EP3)

## Integrantes del Equipo
- **Camila Luna** - *DevOps, Gobernanza & Integración Continua (CI/CD)*
- **Cristóbal Sotelo** - *Infraestructura Cloud, Observabilidad & Control de Versiones*

---

## Información del Proyecto
- **Asignatura:** Ingeniería DevOps (DOY0101)
- **Institución:** Duoc UC
- **Repositorio:** `microservicio-estudiantes`
- **Lenguaje / Framework:** Python / Flask (`pytest`)

---

## Arquitectura, Despliegue y Observabilidad (IE1, IE2, IE3)
El flujo DevOps extiende la integración continua hacia un entorno real en la nube utilizando **AWS EC2** y **Docker**, incorporando monitoreo activo y métricas de desempeño:

- **Despliegue en Entorno Cloud (AWS EC2):** El microservicio Flask se ejecuta contenerizado sobre una instancia EC2 (`54.167.113.149:5000`), desplegándose de forma automatizada mediante GitHub Actions.
- **Monitoreo y Logging (AWS CloudWatch):** El contenedor envía los registros estándar (`stdout`/`stderr`) directamente a CloudWatch Logs. Esto permite auditar peticiones en tiempo real (`/health` -> `200 OK`) y detectar anomalías o errores (`/ruta-inexistente` -> `404 Not Found`)[cite: 14, 15, 16].
- **Dashboard de Métricas Clave:** Se configuró el tablero `Dashboard-DevOps-Estudiantes` en CloudWatch integrando[cite: 13]:
  - **Logs en vivo** de la aplicación.
  - **Uso de infraestructura:** Utilización de CPU (`CPUUtilization`) de la instancia EC2[cite: 13].
  - **Métricas de calidad y entrega:** Cobertura de pruebas unitarias (`CoberturaPruebas` al 99%) y tiempo de despliegue (`TiempoDespliegue` en ~16 segundos)[cite: 13].

---

## Políticas de Cumplimiento y Bloqueo (IE5 e IE6)
- **Auditoría Estática de Seguridad (Bandit):** Integrada en el job `calidad-y-pruebas` del pipeline. Ante vulnerabilidades de severidad alta (como el uso inseguro de `subprocess` con `shell=True`), Bandit retorna `exit code 1`, deteniendo automáticamente la ejecución e impidiendo el despliegue hacia producción[cite: 12].
- **Reglas de Protección de Rama (Branch Protection):** Configuradas en GitHub sobre la rama `main`, bloqueando subidas directas (`push`) y exigiendo que todo *Pull Request* apruebe obligatoriamente el check `calidad-y-pruebas`[cite: 18].

---

## Toma de Decisiones Técnicas Basada en Observabilidad (IE4)
La integración de monitoreo, métricas y auditoría en el pipeline permite tomar decisiones fundamentadas durante todo el ciclo de vida del software:
- **Prevención de riesgos en producción:** El bloqueo automático por Bandit y las reglas de protección en `main` garantizan que código inseguro o sin cobertura mínima nunca llegue al servidor operativo[cite: 12, 18].
- **Respuesta rápida ante incidentes:** El registro centralizado de códigos HTTP en CloudWatch permite detectar picos de errores `404` o `500` tras una actualización, facilitando una reversión (*rollback*) o corrección inmediata[cite: 14, 15].
- **Control de rendimiento y capacidad:** El seguimiento continuo de `CPUUtilization` y `TiempoDespliegue` permite evaluar la estabilidad de la instancia EC2, identificar cuellos de botella en las pruebas y decidir cuándo escalar recursos[cite: 13].

---

## Declaración sobre el Uso Ético de Inteligencia Artificial
Se utilizó **Google Gemini** como herramienta de apoyo exclusivamente para:
- Estructurar y dar formato en Markdown a la documentación técnica del `README.md`.
- Consultar sintaxis de configuración para GitHub Actions, reglas de protección de ramas e integración de logs con AWS CloudWatch.

Todo el código fuente, configuración de servidores en AWS, ejecución de pruebas y validación de seguridad fueron realizados directamente por los integrantes del equipo.  
*Cita:* Duoc UC. (2025). *Guía para el uso ético de Inteligencia Artificial*. Biblioteca Duoc UC. https://bibliotecas.duoc.cl/ia

---

## Reflexiones Individuales (Obligatorias)

### Reflexión - Camila Luna
En esta EV aprendi que no es solo subir un codigo, si no que hay que vigilar en vivo para ver si falla. 
Mi aporte fue conf. los bloqueos en GitHub, revisar la seguridad.

### Reflexión - Cristóbal Sotelo
En el transcurso del proyecto pude aprender y contribuir entendiendo que no es necesario hacer todo a mano, ya que podemos automatizar tareas repetitivas que nos ahorran bastante trabajo, como lo hicimos con el despliegue en AWS EC2. Además, aprendí que con herramientas como Bandit se puede automatizar la seguridad del código, deteniendo el flujo si un cambio viene con una vulnerabilidad o fallo crítico. También comprobé que podemos centralizar logs y métricas en CloudWatch, logrando automatizar la observabilidad de nuestro microservicio para tomar mejores decisiones. Por último, aprendí la importancia que tiene Git en el ámbito tecnológico, mejorando la calidad del trabajo tanto colaborativo como técnico.


### Reflexión - Gerardo Bustos
En el desarollo de este proyecto aprendi como hacer integracion con servicios externos que escanean tu codigo antes de que este sea lanzado al publico para evitar vulnerabilidades

