  // // Navbar toggle
  // const navToggle = document.querySelector('nav-toggle');
  // const navMenu = document.getElementById('navMenu');
  // navToggle.addEventListener('click', () => {
  //   navMenu.classList.toggle('show');
  //   navToggle.classList.toggle('active');
  // });

  // // Reveal sections on scroll with staggered animations
  // function revealOnScroll() {
  //   const reveals = document.querySelectorAll('.reveal');
  //   reveals.forEach(el => {
  //     const windowHeight = window.innerHeight;
  //     const elementTop = el.getBoundingClientRect().top;
  //     if (elementTop < windowHeight - 100 && !el.classList.contains('active')) {
  //       const children = el.querySelectorAll(':scope > *');
  //       children.forEach((child,i)=>{
  //         child.style.transitionDelay = `${i*0.15}s`;
  //       });
  //       el.classList.add('active');
  //     }
  //   });
  // }
  // window.addEventListener('scroll', revealOnScroll);
  // revealOnScroll();

  // // Footer year
  // document.getElementById('year').textContent = new Date().getFullYear();

  // // Carousel generation & functionality
  // const testimonials = [
  //   {quote:"Onvara transformed our brand identity, exceeding expectations.", name:"Alice N.", company:"TechNova", avatar:"images/avatar1.png"},
  //   {quote:"Creative, strategic, and fast! Highly recommended.", name:"Brian K.", company:"MarketWave", avatar:"images/avatar2.png"},
  //   {quote:"Their design approach boosted our engagement tremendously.", name:"Sophie L.", company:"Brandify", avatar:"images/avatar3.png"},
  //   {quote:"Professional team delivering amazing results.", name:"David M.", company:"Lumina", avatar:"images/avatar4.png"}
  // ];

  // const reviews = [
  //   {text:"⭐⭐⭐⭐⭐ Excellent service and communication.","name":"Client A", avatar:"images/name2"},
  //   {text:"⭐⭐⭐⭐ Great design quality, very pleased.","name":"Client B", avatar:"images/avatar6.png"},
  //   {text:"⭐⭐⭐⭐⭐ Highly recommend for branding projects.","name":"Client C", avatar:"images/avatar7.png"},
  //   {text:"⭐⭐⭐⭐ Fast, creative, and professional.","name":"Client D", avatar:"images/name1"}
  // ];

  // function generateCarousel(trackId, items, type){
  //   const track = document.getElementById(trackId);
  //   items.forEach(item => {
  //     const card = document.createElement('div');
  //     card.classList.add('carousel-card');
  //     card.innerHTML = `
  //       <img src="${name1}" alt="${item.name}" class="reviewer-avatar">
  //       ${type==='testimonial'
  //         ? `<p>"${item.quote}"</p><h4>${item.name}</h4><small>${item.company}</small>`
  //         : `<p>${item.text}</p><h4>${item.name}</h4>`}
  //     `;
  //     track.appendChild(card);
  //   });
  // }
  // generateCarousel('testimonialTrack', testimonials,'testimonial');
  // generateCarousel('reviewTrack', reviews,'review');

  // function setupCarousel(carouselSelector, interval=5000){
  //   const carousel = document.querySelector(carouselSelector);
  //   const track = carousel.querySelector('.carousel-track');
  //   const cards = track.children;
  //   const prev = carousel.querySelector('.prev');
  //   const next = carousel.querySelector('.next');
  //   let index = 0;
  //   let autoSlide = setInterval(() => moveNext(), interval);

  //   function update(){
  //     const width = cards[0].offsetWidth + 20;
  //     track.style.transform = `translateX(-${index*width}px)`;
  //   }

  //   function moveNext(){ index = (index+1)%cards.length; update(); }
  //   function movePrev(){ index = (index-1+cards.length)%cards.length; update(); }

  //   next.addEventListener('click', ()=>{ moveNext(); resetInterval(); });
  //   prev.addEventListener('click', ()=>{ movePrev(); resetInterval(); });
  //   carousel.addEventListener('mouseenter', ()=>clearInterval(autoSlide));
  //   carousel.addEventListener('mouseleave', ()=>autoSlide=setInterval(moveNext, interval));

  //   window.addEventListener('resize', update);
  //   update();

  //   function resetInterval(){ clearInterval(autoSlide); autoSlide = setInterval(moveNext, interval); }
  // }

  // setupCarousel('.testimonials-carousel');
  // setupCarousel('.reviews-carousel');
  