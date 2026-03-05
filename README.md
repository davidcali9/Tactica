# Tactica

Herramienta de pentesting automatizado orientado a decisiones.

Tactica es una herramienta creada para automatizar varias fases del pentesting y ayudar a identificar la superficie de ataque de un objetivo. Dependiendo de los servicios detectados, la herramienta ejecuta diferentes módulos de enumeración y análisis de vulnerabilidades.

⚠️ El proyecto está actualmente en desarrollo y seguirá evolucionando con nuevas funcionalidades.

---

# Qué hace Tactica

Actualmente Tactica puede:

- Escanear objetivos usando Nmap
- Detectar puertos y servicios
- Analizar la superficie de ataque
- Enumerar subdominios
- Realizar reconocimiento web
- Fuzzing de directorios
- Escaneo de vulnerabilidades
- Ejecutar módulos dependiendo del servicio detectado

---

# Flujo de funcionamiento

Tactica sigue un flujo simple:

```
Escaneo inicial
↓
Detección de servicios
↓
Análisis de superficie de ataque
↓
Ejecución automática de módulos
↓
Enumeración y detección de vulnerabilidades
```

Esto permite lanzar múltiples herramientas con un solo comando.

---

# Instalación

Primero clona el repositorio:

```bash
git clone https://github.com/davidcali9/tactica.git
cd tactica
```

Después instala las herramientas necesarias:

```bash
sudo apt update
sudo apt install nmap ffuf gobuster hydra enum4linux nikto whatweb nuclei subfinder

pip install ssh-audit
```

Dependiendo del sistema operativo algunos paquetes pueden variar.

---

# Uso

Para ejecutar Tactica solo necesitas indicar un objetivo.

```bash
python tactica.py -t objetivo.com
```

Ejemplo:

```bash
python tactica.py -t scanme.nmap.org
```

Tactica realizará automáticamente:

- escaneo de puertos
- enumeración
- análisis de servicios
- ejecución de módulos ofensivos

---

# Ejemplo de uso

```bash
python tactica.py -t testphp.vulnweb.com
```

La herramienta detectará los servicios disponibles y ejecutará módulos según corresponda.

---

# Estado del proyecto

Tactica está en desarrollo activo.

El objetivo es seguir mejorando el framework con nuevas funcionalidades como:

- pipelines de ataque más avanzados
- mejores módulos ofensivos
- detección de vectores de ataque
- generación automática de reportes
- mejoras en el motor de decisiones
- modo interactivo

---

# Contribuciones

Cualquier sugerencia, mejora o contribución es bienvenida.

Puedes abrir un issue.

---

# Apoya el proyecto

Si te gusta el proyecto y quieres apoyar su desarrollo puedes hacerlo aquí.

<a href="https://www.buymeacoffee.com/davidcanasz" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" height="45" alt="Buy Me a Coffee">
</a>
