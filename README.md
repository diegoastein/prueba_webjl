# 🚀 Configurador Web Interactivo de Sitios de Obras y Construcción

Este proyecto contiene dos plantillas web profesionales para empresas constructoras y de infraestructura vial: **agy** y **clau**. 

Para facilitar la personalización de todos los datos (nombres de empresa, emails, teléfonos, direcciones, imágenes, proyectos y maquinarias) sin tener que editar el código HTML directamente, hemos implementado una **Herramienta de Configuración Web Visual e Interactiva**.

---

## 🛠️ Estructura del Sistema

- **`configurador.html`**: Panel visual interactivo (HTML/CSS/JS) para cargar todos los datos e imágenes de tu empresa en un solo lugar.
- **`configuracion_web.json`**: Archivo de base de datos JSON que almacena tus configuraciones.
- **`aplicar_configuracion.py`**: Script de Python que compila automáticamente tus datos en las webs reales.
- **`[web]/index.template.html`**: Plantilla base que contiene las variables `{{PLACEHOLDERS}}` utilizadas por el compilador.
- **`[web]/index.html`**: El archivo final generado y listo para ser subido a producción.

---

## 💻 Instrucciones de Uso (Paso a Paso)

### Paso 1: Completar tus datos visualmente
1. Haz doble clic sobre el archivo **[configurador.html](file:///home/diegosteinberg/prueba_webjl/configurador.html)** para abrirlo en tu navegador favorito.
2. Navega por las pestañas del menú lateral y personaliza los textos, estadísticas, URLs de imágenes y mapas con la información real de tu negocio.
3. Al finalizar, haz clic en **"Exportar JSON (Descargar)"**. Esto descargará automáticamente el archivo `configuracion_web.json`.
   * *Opcional*: También puedes presionar el botón **"Copiar JSON"** y pegarlo en un archivo nuevo.

### Paso 2: Guardar el archivo en el proyecto
Mueve o guarda el archivo descargado (`configuracion_web.json`) en la raíz de este proyecto (junto a este `README.md` y `configurador.html`).

### Paso 3: Compilar y aplicar los cambios
Abre una terminal en esta carpeta y ejecuta el compilador:
```bash
python3 aplicar_configuracion.py
```

El script actualizará de forma instantánea tanto **[agy/index.html](file:///home/diegosteinberg/prueba_webjl/agy/index.html)** como **[clau/index.html](file:///home/diegosteinberg/prueba_webjl/clau/index.html)** con tu información personalizada.

---

## ⚙️ Características Destacadas

- **Valores Iniciales:** Al abrir el configurador por primera vez, verás valores de ejemplo de una empresa constructora real para que puedas experimentar o realizar cambios rápidos sobre una base firme.
- **Enlace de Marcado Rápido Autogenerado:** Solo ingresa tu número telefónico normal y el script de Python limpiará los caracteres automáticamente para que los enlaces `tel:` funcionen perfectamente en celulares.
- **Templates Protegidos:** Puedes ejecutar el configurador y compilar tantas veces como quieras; el script siempre leerá el archivo `.template.html` original de respaldo para generar el `index.html` final, asegurando que tus variables nunca se borren.
