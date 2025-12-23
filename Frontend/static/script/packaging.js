const navToggle = document.getElementById('navToggle');
const navList = document.getElementById('navList');
navToggle.addEventListener('click', ()=>{
  const shown = navList.style.display === 'flex';
  navList.style.display = shown ? '' : 'flex';
  navList.style.flexDirection = 'column';
  navList.style.gap = '8px';
  navList.style.background = 'rgba(0,0,0,0.05)';
  navList.style.padding = '12px';
  navList.style.borderRadius = '10px';
  navList.style.position = 'absolute';
  navList.style.right = '18px';
  navList.style.top = '64px';
});

/* ===== FILTER GALLERY ===== */
document.querySelectorAll('.filter-btn').forEach(btn=>{
  btn.addEventListener('click', ()=>{
    document.querySelectorAll('.filter-btn').forEach(b=>b.classList.remove('active'));
    btn.classList.add('active');
    const filter = btn.getAttribute('data-filter');
    const cards = document.querySelectorAll('.gallery .card');
    cards.forEach(c=>{
      const cat = c.getAttribute('data-category');
      c.style.display = (filter==='all'||cat===filter)?'':'none';
    });
  });
});

/* ===== MODAL ZOOM ===== */
const modal = document.getElementById('modal');
const modalImg = document.getElementById('modalImg');
const modalTitle = document.getElementById('modalTitle');
const modalSubtitle = document.getElementById('modalSubtitle');
const modalClose = document.getElementById('modalClose');

document.querySelectorAll('.card img, .carousel-track img').forEach(item=>{
  item.addEventListener('click', ()=>{
    const src = item.src;
    const title = item.alt;
    const subtitle = item.closest('.card')?.querySelector('p')?.innerText || '';
    modalImg.src = src;
    modalTitle.textContent = title;
    modalSubtitle.textContent = subtitle;
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
  });
});

modalClose.addEventListener('click', closeModal);
modal.addEventListener('click', e=>{ if(e.target===modal) closeModal(); });
document.addEventListener('keydown', e=>{ if(e.key==='Escape') closeModal(); });

function closeModal(){
  modal.classList.remove('open');
  document.body.style.overflow='';
}

/* ===== WHATSAPP ===== */
document.querySelector('.whatsapp-btn').addEventListener('click', ()=>{
  window.open('https://wa.me/+254702943175','_blank');
});

/* ===== CAROUSEL ===== */
document.querySelectorAll('.carousel').forEach(carousel=>{
  const track = carousel.querySelector('.carousel-track');
  const slides = Array.from(track.children);
  const prevBtn = carousel.querySelector('.prev');
  const nextBtn = carousel.querySelector('.next');
  const dotsContainer = carousel.querySelector('.carousel-dots');
  let currentIndex = 0;

  slides.forEach((_,i)=>{
    const dot = document.createElement('button');
    dot.classList.add('dot');
    if(i===0) dot.classList.add('active');
    dot.addEventListener('click', ()=>{ currentIndex=i; updateCarousel(); });
    dotsContainer.appendChild(dot);
  });

  function updateCarousel(){
    const width = slides[0].getBoundingClientRect().width + 12; // gap included
    track.style.transform = `translateX(-${width*currentIndex}px)`;
    dotsContainer.querySelectorAll('.dot').forEach((d,i)=> d.classList.toggle('active', i===currentIndex));
  }

  prevBtn.addEventListener('click', ()=>{
    currentIndex = (currentIndex-1+slides.length)%slides.length;
    updateCarousel();
  });
  nextBtn.addEventListener('click', ()=>{
    currentIndex = (currentIndex+1)%slides.length;
    updateCarousel();
  });

  window.addEventListener('resize', updateCarousel);
});