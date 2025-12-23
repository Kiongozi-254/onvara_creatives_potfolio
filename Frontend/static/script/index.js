document.addEventListener("DOMContentLoaded", function () {
  // ===== TYPED HERO TEXT =====
  (function typeText() {
    const texts = ["Onvara Creatives", "We Design", "We Brand", "We Print", "We Create Experiences"];
    const typingSpeed = 110;
    const el = document.getElementById("typed-text");
    if (!el) return;
    let textIndex = 0; let charIndex = 0;
    function type() {
      if (charIndex < texts[textIndex].length) {
        el.textContent += texts[textIndex].charAt(charIndex);
        charIndex++; setTimeout(type, typingSpeed);
      } else {
        textIndex = (textIndex + 1) % texts.length; charIndex = 0;
        setTimeout(()=>{ el.textContent=""; type(); },1000);
      }
    }
    type();
  })();

  // ===== NAVBAR TOGGLE =====
  const navToggle = document.querySelector('.nav-toggle');
  const navList = document.querySelector('.nav-list');
  navToggle.addEventListener('click', () => {
    navList.classList.toggle('show');
    navToggle.classList.toggle('active');
  });

  // ===== FOOTER YEAR =====
  const yearEl = document.getElementById('year');
  if(yearEl) yearEl.textContent = new Date().getFullYear();
});