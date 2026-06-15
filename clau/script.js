/* ================================================================
   SCRIPT.JS — Sitio institucional constructora
   ================================================================
   Contenido:
     1. Navbar: scroll + estilo activo + highlight sección actual
     2. Menú mobile (hamburguesa)
     3. Scroll suave (polyfill para safari antiguo)
     4. Fade-in al scroll (Intersection Observer)
     5. Validación del formulario de contacto
     6. Año dinámico en el footer
   ================================================================ */

/* ================================================================
   1. NAVBAR — cambia estilo al hacer scroll
   ================================================================ */
const navbar     = document.getElementById('navbar');
const sections   = document.querySelectorAll('section[id]');
const navLinks   = document.querySelectorAll('.navbar__link');

function onScroll() {
    /* Clase is-scrolled: fondo oscuro cuando no está en el top */
    if (window.scrollY > 60) {
        navbar.classList.add('is-scrolled');
    } else {
        navbar.classList.remove('is-scrolled');
    }

    /* Marcar link activo según sección visible */
    const scrollMid = window.scrollY + window.innerHeight / 3;
    sections.forEach(section => {
        const top    = section.offsetTop;
        const bottom = top + section.offsetHeight;
        const id     = section.getAttribute('id');
        const link   = document.querySelector(`.navbar__link[href="#${id}"]`);
        if (link) {
            link.classList.toggle('is-active', scrollMid >= top && scrollMid < bottom);
        }
    });
}

window.addEventListener('scroll', onScroll, { passive: true });
onScroll(); /* ejecutar al cargar */

/* ================================================================
   2. MENÚ MOBILE — hamburguesa
   ================================================================ */
const hamburger = document.getElementById('hamburger');
const navMenu   = document.getElementById('navMenu');

function setMenuOpen(open) {
    navMenu.classList.toggle('is-open', open);
    hamburger.classList.toggle('is-active', open);
    hamburger.setAttribute('aria-expanded', String(open));
    /* Bloquear scroll del body mientras el menú está abierto */
    document.body.style.overflow = open ? 'hidden' : '';
}

hamburger.addEventListener('click', () => {
    setMenuOpen(!navMenu.classList.contains('is-open'));
});

/* Cerrar menú al hacer click en un link */
navLinks.forEach(link => {
    link.addEventListener('click', () => setMenuOpen(false));
});

/* Cerrar menú al hacer click fuera */
document.addEventListener('click', e => {
    if (
        navMenu.classList.contains('is-open') &&
        !navMenu.contains(e.target) &&
        !hamburger.contains(e.target)
    ) {
        setMenuOpen(false);
    }
});

/* Cerrar menú con Escape */
document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && navMenu.classList.contains('is-open')) {
        setMenuOpen(false);
        hamburger.focus();
    }
});

/* ================================================================
   3. SCROLL SUAVE — para navegadores que no respetan CSS scroll-behavior
   ================================================================ */
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const targetId = this.getAttribute('href');
        if (!targetId || targetId === '#') return;

        const target = document.querySelector(targetId);
        if (!target) return;

        e.preventDefault();

        const navHeight = navbar.offsetHeight;
        const targetTop = target.getBoundingClientRect().top + window.scrollY - navHeight;

        window.scrollTo({ top: targetTop, behavior: 'smooth' });
    });
});

/* ================================================================
   4. FADE-IN AL SCROLL — Intersection Observer API
   ================================================================ */
const fadeEls = document.querySelectorAll('.fade-in');

if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
        entries => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                    observer.unobserve(entry.target); /* dispara una sola vez */
                }
            });
        },
        {
            threshold: 0.10,
            rootMargin: '0px 0px -32px 0px'
        }
    );
    fadeEls.forEach(el => observer.observe(el));
} else {
    /* Fallback para navegadores sin soporte (muy poco probable) */
    fadeEls.forEach(el => el.classList.add('is-visible'));
}

/* ================================================================
   5. FORMULARIO DE CONTACTO — validación JS
   ================================================================ */
const contactForm = document.getElementById('contactForm');
const formSuccess = document.getElementById('formSuccess');

if (contactForm) {

    contactForm.addEventListener('submit', function (e) {
        e.preventDefault(); /* siempre prevenir — formulario simulado */

        let valid = true;

        /* — Validar nombre — */
        const nombre      = document.getElementById('nombre');
        const nombreError = document.getElementById('nombreError');
        if (!nombre.value.trim()) {
            setFieldError(nombre, nombreError, 'Por favor ingresá tu nombre completo.');
            valid = false;
        } else {
            clearFieldError(nombre, nombreError);
        }

        /* — Validar email — */
        const email      = document.getElementById('email');
        const emailError = document.getElementById('emailError');
        const emailOk    = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim());
        if (!email.value.trim() || !emailOk) {
            setFieldError(email, emailError, 'Ingresá una dirección de email válida.');
            valid = false;
        } else {
            clearFieldError(email, emailError);
        }

        /* — Validar mensaje — */
        const mensaje      = document.getElementById('mensaje');
        const mensajeError = document.getElementById('mensajeError');
        if (!mensaje.value.trim() || mensaje.value.trim().length < 10) {
            setFieldError(mensaje, mensajeError, 'El mensaje debe tener al menos 10 caracteres.');
            valid = false;
        } else {
            clearFieldError(mensaje, mensajeError);
        }

        if (!valid) {
            /* Hacer foco en el primer campo con error */
            const firstError = contactForm.querySelector('.is-error');
            if (firstError) {
                firstError.scrollIntoView({ behavior: 'smooth', block: 'center' });
                firstError.focus();
            }
            return;
        }

        /*
         * PLACEHOLDER: Aquí iría el envío real (fetch a Formspree, etc.).
         * Por ahora se muestra el mensaje de éxito como simulación.
         * Ejemplo con Formspree:
         *
         * fetch('https://formspree.io/f/[ID]', {
         *   method: 'POST',
         *   headers: { 'Accept': 'application/json' },
         *   body: new FormData(contactForm)
         * }).then(r => { if (r.ok) showSuccess(); });
         */
        showFormSuccess();
    });

    /* Limpiar error en tiempo real cuando el usuario escribe */
    ['nombre', 'email', 'mensaje'].forEach(id => {
        const field = document.getElementById(id);
        const errorEl = document.getElementById(id + 'Error');
        if (field && errorEl) {
            field.addEventListener('input', () => {
                if (field.classList.contains('is-error') && field.value.trim().length > 0) {
                    clearFieldError(field, errorEl);
                }
            });
        }
    });
}

function setFieldError(field, errorEl, msg) {
    field.classList.add('is-error');
    errorEl.textContent = msg;
}

function clearFieldError(field, errorEl) {
    field.classList.remove('is-error');
    errorEl.textContent = '';
}

function showFormSuccess() {
    contactForm.hidden = true;
    formSuccess.hidden = false;
    formSuccess.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

/* ================================================================
   6. AÑO DINÁMICO EN EL FOOTER
   ================================================================ */
const yearEl = document.getElementById('currentYear');
if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
}
