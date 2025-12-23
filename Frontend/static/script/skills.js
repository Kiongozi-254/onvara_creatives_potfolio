// CIRCLE ANIMATION
const circles = document.querySelectorAll('.circle');
circles.forEach(circle => {
    const percent = circle.getAttribute('data-percent');
    circle.style.setProperty('--percent', percent);
});
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
    if(entry.isIntersecting){
        entry.target.classList.add('animate');
    }
    });
}, { threshold: 0.5 });
circles.forEach(circle => observer.observe(circle));

// NAVBAR TOGGLE
const navToggle = document.getElementById('navToggle');
const navMenu = document.getElementById('navMenu');
navToggle.addEventListener('click', () => {
    navMenu.classList.toggle('active');
    navToggle.classList.toggle('active');
});
