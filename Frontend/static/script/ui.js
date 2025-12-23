// IntersectionObserver for fade-up animation
const projects = [...document.querySelectorAll('.project-card')];
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
    if(entry.isIntersecting){
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
    }
    });
}, { threshold: 0.1 });
projects.forEach(p => observer.observe(p));

// Filters
const chips = [...document.querySelectorAll('.chip')];
chips.forEach(chip => {
    chip.addEventListener('click', () => {
    chips.forEach(c => { c.classList.remove('active'); c.setAttribute('aria-pressed','false'); });
    chip.classList.add('active'); chip.setAttribute('aria-pressed','true');

    const filter = chip.dataset.filter;
    projects.forEach(p => {
        const match = filter === 'all' || p.dataset.cat === filter;
        p.style.display = match ? 'block' : 'none';
    });
    });
});

// Load More
let currentBatch = 1;
const loadBtn = document.getElementById('loadMore');
const revealBatch = () => {
    projects.forEach(p => {
    const batch = Number(p.dataset.load || 1);
    if(batch <= currentBatch){ p.style.display = 'block'; }
    });
    currentBatch++;
    if(!projects.some(p => Number(p.dataset.load || 1) >= currentBatch)){
    loadBtn.style.display = 'none';
    }
};
// Hide batch >1 initially
projects.forEach(p => { if(Number(p.dataset.load || 1) > 1) p.style.display = 'none'; });
loadBtn.addEventListener('click', revealBatch);

// Modal
const modal = document.getElementById('modal');
const modalMedia = document.getElementById('modalMedia');
const modalTitle = document.getElementById('modalTitle');
const modalDesc = document.getElementById('modalDesc');
const visitLink = document.getElementById('visitLink');
const closeModal = document.getElementById('closeModal');

function openModal(card){
    const media = card.querySelector('img').cloneNode(true);
    modalMedia.innerHTML = '';
    modalMedia.appendChild(media);

    modalTitle.textContent = card.querySelector('.project-title').textContent;
    modalDesc.textContent = card.querySelector('.project-desc').textContent;
    visitLink.href = card.dataset.github;

    modal.classList.add('open');
    modal.setAttribute('aria-hidden','false');
}

projects.forEach(card => {
    card.addEventListener('click', e => {
    if(e.target.tagName.toLowerCase() === 'a') return;
    openModal(card);
    });
});

closeModal.addEventListener('click', () => {
    modal.classList.remove('open');
    modal.setAttribute('aria-hidden','true');
    modalMedia.innerHTML = '';
});
modal.addEventListener('click', e => { if(e.target===modal){ closeModal.click(); } });
window.addEventListener('keydown', e => { if(e.key==='Escape' && modal.classList.contains('open')) closeModal.click(); });