/* script.js
   - typed hero headline
   - mobile left slide menu open/close
   - simple accessibility tweaks
*/

document.addEventListener("DOMContentLoaded", function () {

  /* -----------------------------
     TYPED HERO TEXT
     ----------------------------- */
  (function typeText() {
  const texts = ["Onvara Creatives", "We Design", "We Brand", "We Print", "We Create Experiences"];
  const typingSpeed = 110;
  const el = document.getElementById("typed-text");
  if (!el) return;

  let textIndex = 0;
  let charIndex = 0;

  function type() {
    if (charIndex < texts[textIndex].length) {
      el.textContent += texts[textIndex].charAt(charIndex);
      charIndex++;
      setTimeout(type, typingSpeed);
    } else {
      // Move to next text after a short delay
      textIndex = (textIndex + 1) % texts.length;
      charIndex = 0;
      setTimeout(() => {
        el.textContent = ""; // clear text before typing next
        type();
      }, 1000); // 1s delay before next phrase
    }
  }

  type();
})();

  /* -----------------------------
     MOBILE LEFT SLIDE MENU
     ----------------------------- */
  (function mobileMenu() {
    const menuToggle = document.getElementById("menuToggle");
    const mobileMenu = document.getElementById("mobileMenu");
    const mobileClose = document.getElementById("mobileClose");

    if (!menuToggle || !mobileMenu) return;

    function openMenu() {
      mobileMenu.classList.add("open");
      mobileMenu.setAttribute("aria-hidden", "false");
      menuToggle.setAttribute("aria-expanded", "true");
      // trap focus if needed (simple)
      mobileMenu.querySelector("a, button")?.focus();
    }

    function closeMenu() {
      mobileMenu.classList.remove("open");
      mobileMenu.setAttribute("aria-hidden", "true");
      menuToggle.setAttribute("aria-expanded", "false");
      menuToggle.focus();
    }

    menuToggle.addEventListener("click", openMenu);
    mobileClose.addEventListener("click", closeMenu);

    // close on ESC
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && mobileMenu.classList.contains("open")) {
        closeMenu();
      }
    });

    // close when clicking a link inside the menu
    mobileMenu.addEventListener("click", function (e) {
      const t = e.target;
      if (t.tagName === "A") {
        closeMenu();
      }
    });
  })();

  /* -----------------------------
     FOOTER YEAR
     ----------------------------- */
  (function setYear() {
    const y = new Date().getFullYear();
    const el = document.getElementById("year");
    if (el) el.textContent = y;
  })();

});
// Navbar toggle
const navToggle = document.querySelector('.nav-toggle');
const navList = document.querySelector('.nav-list');

navToggle.addEventListener('click', () => {
  navList.classList.toggle('show');
  navToggle.classList.toggle('active');
});

// Footer toggle
const footerBtn = document.querySelector('.footer-toggle-btn');
const footerLinks = document.querySelector('.footer-toggle-links');

footerBtn.addEventListener('click', () => {
  footerLinks.classList.toggle('show');
});

// Current year
document.getElementById('year').textContent = new Date().getFullYear();
