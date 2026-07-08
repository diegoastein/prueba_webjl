document.getElementById('contactForm').addEventListener('submit', (e) => {
    e.preventDefault();
    alert('¡Gracias por tu consulta! Te contactaremos pronto.');
    e.target.reset();
});
