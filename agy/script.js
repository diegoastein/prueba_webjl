document.addEventListener('DOMContentLoaded', () => {

    /* ========================================== */
    /* MOBILE NAVIGATION MENU                     */
    /* ========================================== */
    const hamburgerBtn = document.getElementById('hamburgerBtn');
    const navMenu = document.getElementById('navMenu');
    const navLinks = document.querySelectorAll('.nav-link');

    // Toggle menu
    if (hamburgerBtn && navMenu) {
        hamburgerBtn.addEventListener('click', () => {
            const isOpen = navMenu.classList.contains('open');
            if (isOpen) {
                closeMobileMenu();
            } else {
                openMobileMenu();
            }
        });
    }

    // Close menu when clicking a link
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            closeMobileMenu();
        });
    });

    function openMobileMenu() {
        navMenu.classList.add('open');
        hamburgerBtn.classList.add('open');
        hamburgerBtn.setAttribute('aria-expanded', 'true');
        document.body.style.overflow = 'hidden'; // Prevents scrolling behind the menu
    }

    function closeMobileMenu() {
        navMenu.classList.remove('open');
        hamburgerBtn.classList.remove('open');
        hamburgerBtn.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = 'auto'; // Restores scrolling
    }


    /* ========================================== */
    /* STICKY HEADER                              */
    /* ========================================== */
    const header = document.getElementById('header');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('sticky');
        } else {
            header.classList.remove('sticky');
        }
    });


    /* ========================================== */
    /* ACTIVE NAV LINK ON SCROLL (SCROLL SPY)     */
    /* ========================================== */
    const sections = document.querySelectorAll('section');
    
    const navObserverOptions = {
        root: null,
        rootMargin: '-30% 0px -60% 0px', // Triggers when the section is around the center-top of viewport
        threshold: 0
    };

    const navObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const sectionId = entry.target.getAttribute('id');
                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${sectionId}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }, navObserverOptions);

    sections.forEach(section => {
        navObserver.observe(section);
    });


    /* ========================================== */
    /* SCROLL REVEAL ANIMATIONS                   */
    /* ========================================== */
    const revealElements = document.querySelectorAll('.reveal');

    const revealObserverOptions = {
        root: null,
        rootMargin: '0px 0px -100px 0px', // Triggers slightly before element enters view
        threshold: 0.1
    };

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target); // Animates only once
            }
        });
    }, revealObserverOptions);

    revealElements.forEach(element => {
        revealObserver.observe(element);
    });


    /* ========================================== */
    /* STATS COUNTER COUNT-UP ANIMATION          */
    /* ========================================== */
    const statNumbers = document.querySelectorAll('.stat-number');
    let countersStarted = false;

    const startCounters = () => {
        statNumbers.forEach(stat => {
            const target = parseInt(stat.getAttribute('data-target'), 10);
            const duration = 2000; // 2 seconds animation
            const stepTime = Math.abs(Math.floor(duration / target));
            let current = 0;

            const timer = setInterval(() => {
                current += 1;
                stat.textContent = `+${current}`;
                if (current >= target) {
                    stat.textContent = `+${target}`;
                    clearInterval(timer);
                }
            }, stepTime);
        });
    };

    // Trigger counter when about section enters viewport
    const aboutSection = document.getElementById('nosotros');
    if (aboutSection && statNumbers.length > 0) {
        const statsObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting && !countersStarted) {
                    countersStarted = true;
                    startCounters();
                }
            });
        }, { threshold: 0.2 });

        statsObserver.observe(aboutSection);
    }


    /* ========================================== */
    /* CONTACT FORM VALIDATION & HANDLING         */
    /* ========================================== */
    const contactForm = document.getElementById('contactForm');
    const formSuccess = document.getElementById('formSuccess');
    const formError = document.getElementById('formError');

    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();

            // Clear previous message states
            formSuccess.style.display = 'none';
            formError.style.display = 'none';

            // Fields
            const nameInput = document.getElementById('name');
            const emailInput = document.getElementById('email');
            const messageInput = document.getElementById('message');
            
            // Validators
            let isValid = true;

            // Name validation
            if (!nameInput.value.trim()) {
                showValidationError(nameInput);
                isValid = false;
            } else {
                clearValidationError(nameInput);
            }

            // Email validation
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailInput.value.trim() || !emailRegex.test(emailInput.value.trim())) {
                showValidationError(emailInput);
                isValid = false;
            } else {
                clearValidationError(emailInput);
            }

            // Message validation
            if (!messageInput.value.trim()) {
                showValidationError(messageInput);
                isValid = false;
            } else {
                clearValidationError(messageInput);
            }

            if (isValid) {
                // Mock form submission
                const submitButton = contactForm.querySelector('button[type="submit"]');
                const originalText = submitButton.textContent;
                
                submitButton.disabled = true;
                submitButton.textContent = 'Enviando...';

                // Simulate API call or mailto redirection
                setTimeout(() => {
                    submitButton.disabled = false;
                    submitButton.textContent = originalText;
                    
                    // Show success feedback
                    formSuccess.style.display = 'block';
                    contactForm.reset();

                    // Optional: redirect to a mailto action if the user prefers that
                    // window.location.href = `mailto:contacto@empresa.com.ar?subject=${encodeURIComponent(contactForm.subject.value)}&body=${encodeURIComponent(messageInput.value)}`;
                }, 1500);
            } else {
                formError.style.display = 'block';
            }
        });
    }

    function showValidationError(inputElement) {
        const group = inputElement.closest('.form-group');
        if (group) {
            group.classList.add('invalid');
        }
    }

    function clearValidationError(inputElement) {
        const group = inputElement.closest('.form-group');
        if (group) {
            group.classList.remove('invalid');
        }
    }
});
