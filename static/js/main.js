document.addEventListener('DOMContentLoaded', () => {

    /* --- Mobile Menu Toggle --- */
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileLinks = document.querySelectorAll('.mobile-link');
    
    // Toggle menu visibility
    menuBtn.addEventListener('click', () => {
        mobileMenu.classList.toggle('hidden');
        
        // toggle icon between bars and times (close)
        const icon = menuBtn.querySelector('i');
        if(mobileMenu.classList.contains('hidden')) {
            icon.classList.remove('fa-times');
            icon.classList.add('fa-bars');
        } else {
            icon.classList.remove('fa-bars');
            icon.classList.add('fa-times');
        }
    });

    // Close menu when a link is clicked
    mobileLinks.forEach(link => {
        link.addEventListener('click', () => {
            mobileMenu.classList.add('hidden');
            const icon = menuBtn.querySelector('i');
            icon.classList.remove('fa-times');
            icon.classList.add('fa-bars');
        });
    });

    /* --- Scroll Interactions & Reveal Animations --- */
    
    // Setup observer for reveal animations on scroll
    const revealElements = document.querySelectorAll('.reveal');
    const progressBars = document.querySelectorAll('.progress-bar');
    
    const revealOptions = {
        threshold: 0.15,
        rootMargin: "0px 0px -50px 0px"
    };

    const revealOnScroll = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (!entry.isIntersecting) return;
            
            // Add active class to reveal element
            entry.target.classList.add('active');
            
            // If the revealed element contains skill progress bars, animate them
            if (entry.target.querySelector('.progress-bar')) {
                const bars = entry.target.querySelectorAll('.progress-bar');
                bars.forEach(bar => {
                    // pull width from css custom variable set in template
                    const targetWidth = bar.style.getPropertyValue('--target-width');
                    bar.style.width = targetWidth;
                });
            }
            
            // Stop observing once revealed
            observer.unobserve(entry.target);
        });
    }, revealOptions);

    revealElements.forEach(el => revealOnScroll.observe(el));

    /* --- Navbar Scroll Effect --- */
    const navbar = document.getElementById('navbar');
    
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('py-2');
            navbar.classList.remove('py-4');
            navbar.classList.add('shadow-lg');
            navbar.classList.replace('bg-gray-900/80', 'bg-gray-950/95');
        } else {
            navbar.classList.add('py-4');
            navbar.classList.remove('py-2');
            navbar.classList.remove('shadow-lg');
            navbar.classList.replace('bg-gray-950/95', 'bg-gray-900/80');
        }
    });

});
