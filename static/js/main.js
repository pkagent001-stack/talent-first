// FAQ Accordion
document.querySelectorAll('.faq-question').forEach(button => {
    button.addEventListener('click', () => {
        const item = button.parentElement;
        const answer = item.querySelector('.faq-answer');
        const isOpen = item.classList.contains('open');
        
        // Close all items
        document.querySelectorAll('.faq-item').forEach(i => {
            i.classList.remove('open');
            i.querySelector('.faq-answer').style.maxHeight = '0';
        });
        
        // Toggle current item
        if (!isOpen) {
            item.classList.add('open');
            answer.style.maxHeight = answer.scrollHeight + 'px';
        }
    });
});

// Intersection Observer for animations
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, { threshold: 0.1 });

document.querySelectorAll('.animate-in').forEach(el => observer.observe(el));

// Hide flash messages after 5 seconds
document.querySelectorAll('.flash').forEach(flash => {
    setTimeout(() => {
        flash.style.animation = 'slideIn 0.3s ease-out reverse';
        setTimeout(() => flash.remove(), 300);
    }, 5000);
});

// Mobile menu toggle
document.querySelector('.mobile-menu-toggle')?.addEventListener('click', () => {
    const nav = document.querySelector('.nav');
    const ctas = document.querySelector('.header-ctas');
    if (nav) nav.style.display = nav.style.display === 'flex' ? 'none' : 'flex';
    if (ctas) ctas.style.display = ctas.style.display === 'flex' ? 'none' : 'flex';
});