# Sitio Web Institucional - Empresa Constructora / Vial

Sitio web estático institucional desarrollado en **HTML5, CSS3 y JavaScript vanilla** (sin frameworks ni dependencias de construcción). Diseñado específicamente para empresas del sector vial, logística y construcciones civiles en Argentina.

Este proyecto está optimizado como una **landing page de alto impacto (Single Page)** con navegación fluida por anclas internas, diseño adaptativo mobile-first, y listo para ser desplegado de forma gratuita en **GitHub Pages**.

---

## 📂 Estructura del Proyecto

El sitio web está organizado de forma simple y modular:

*   [`index.html`](file:///home/diegosteinberg/prueba_webjl/agy/index.html): Estructura del sitio, contenido y enlaces. Comentado detalladamente con etiquetas `<!-- CLIENTE: ... -->` indicando dónde realizar los reemplazos.
*   [`styles.css`](file:///home/diegosteinberg/prueba_webjl/agy/styles.css): Diseño visual, tipografías (Inter y Montserrat), colores adaptables y reglas responsive.
*   [`script.js`](file:///home/diegosteinberg/prueba_webjl/agy/script.js): Lógica para el menú móvil, navbar adhesiva (sticky), scroll activo automático, animaciones de aparición al hacer scroll (reveal) y validación de formulario de contacto.

---

## 🎨 Personalización del Contenido y Diseño

### 1. Reemplazo de Textos e Imágenes
Abrí [`index.html`](file:///home/diegosteinberg/prueba_webjl/agy/index.html) en tu editor de código. Buscá las marcas anotadas como:
*   `[NOMBRE DE LA EMPRESA]` o `[CONSTRUCTORA XY]`
*   Las secciones de comentarios: `<!-- CLIENTE: Reemplazar con ... -->`

Ahí podrás modificar los textos de la reseña institucional, los números de contacto, las estadísticas y las URLs de las imágenes.

### 2. Ajuste de Paleta de Colores
En la parte superior de [`styles.css`](file:///home/diegosteinberg/prueba_webjl/agy/styles.css), encontrarás la sección `:root` con las variables CSS del proyecto:


```css
:root {
    --color-primary: #12151c;       /* Fondo oscuro principal */
    --color-accent: #f29f05;        /* Amarillo/Naranja vial (acento principal) */
    --color-accent-hover: #d97706;  /* Tono más oscuro de acento para hovers */
    --color-text-dark: #1e293b;     /* Texto principal en secciones claras */
    /* ... */
}
```
Si querés cambiar el color corporativo (por ejemplo, a un verde institucional o azul vial), solo debés actualizar el valor hexadecimal de `--color-accent` y `--color-accent-hover`. Todo el sitio se adaptará automáticamente.

---

## 💻 Ejecución en Entorno Local

Para visualizar el sitio y probar las interacciones locales, podés usar cualquier servidor local de archivos estáticos.

### Opción A: Extensión de VS Code (Recomendado)
Instalá la extensión **Live Server** en Visual Studio Code. Luego, abrí el archivo `index.html` y hacé clic en **"Go Live"** en la barra inferior.

### Opción B: Usando Node.js (Terminal)
Si tenés Node.js instalado, ejecutá el siguiente comando en el directorio del proyecto para iniciar un servidor local rápido:
```bash
npx serve
```
Luego abrí `http://localhost:3000` en tu navegador.

---

## 🚀 Despliegue en GitHub Pages (Paso a Paso)

Este proyecto está diseñado para funcionar nativamente en hosting estático. Para publicarlo gratis en GitHub Pages:

1.  **Crear un Repositorio**: Iniciá sesión en GitHub y creá un nuevo repositorio público (ej: `nombre-constructora`).
2.  **Subir los Archivos**: Subí los archivos `index.html`, `styles.css` y `script.js` a la rama principal (`main` o `master`).
3.  **Configurar Pages**:
    *   Andá a la pestaña **Settings** (Configuración) de tu repositorio de GitHub.
    *   En la barra lateral izquierda, seleccioná **Pages**.
    *   Bajo **Build and deployment**, seleccioná en *Source*: **Deploy from a branch**.
    *   En *Branch*, seleccioná la rama `main` (o `master`) y la carpeta `/ (root)`. Hacé clic en **Save**.
4.  **Listo**: En unos minutos, GitHub generará tu enlace público (ej: `https://tu-usuario.github.io/nombre-constructora/`).

---

## ✅ Características del Código

*   **Sin dependencias pesadas**: Carga ultrarrápida al utilizar JavaScript puro.
*   **Iconografía nativa**: Iconos incrustados directamente como SVGs para optimizar rendimiento y visualización en pantallas Retina.
*   **Animación fluida**: Animación del contador de estadísticas mediante Javascript al ingresar a la sección de Nosotros.
*   **Validaciones**: Validación en tiempo real del formulario de contacto para evitar envíos con campos inválidos o vacíos.
