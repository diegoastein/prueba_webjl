// Formulario de contacto
document.getElementById('contactForm').addEventListener('submit', (e) => {
    e.preventDefault();
    alert('Gracias por tu consulta. Nuestro equipo se pondrá en contacto pronto.');
    e.target.reset();
});
