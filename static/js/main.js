// Navbar scroll effect
window.addEventListener('scroll', () => {
  const nav = document.getElementById('mainNav');
  if (nav) {
    if (window.scrollY > 50) {
      nav.style.background = 'rgba(10,10,15,0.98)';
      nav.style.boxShadow = '0 2px 30px rgba(124,58,237,0.15)';
    } else {
      nav.style.background = 'rgba(10,10,15,0.85)';
      nav.style.boxShadow = 'none';
    }
  }
});

// Intersection Observer for fade-in
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.1 });
document.querySelectorAll('.fade-in').forEach(el => observer.observe(el));

// Skill bar animation
const skillObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const bars = entry.target.querySelectorAll('.skill-bar-fill');
      bars.forEach(bar => {
        const pct = bar.getAttribute('data-pct');
        bar.style.width = pct + '%';
      });
    }
  });
}, { threshold: 0.3 });
document.querySelectorAll('.skills-section').forEach(el => skillObserver.observe(el));

// Typed effect for hero
const typed = document.querySelector('.typed-text');
if (typed) {
  const words = ['Full Stack Developer', 'Django Developer', 'Python Enthusiast', 'UI/UX Lover'];
  let wordIndex = 0, charIndex = 0, isDeleting = false;
  function type() {
    const current = words[wordIndex];
    if (isDeleting) {
      typed.textContent = current.substring(0, charIndex - 1);
      charIndex--;
    } else {
      typed.textContent = current.substring(0, charIndex + 1);
      charIndex++;
    }
    if (!isDeleting && charIndex === current.length) {
      isDeleting = true;
      setTimeout(type, 1800);
    } else if (isDeleting && charIndex === 0) {
      isDeleting = false;
      wordIndex = (wordIndex + 1) % words.length;
      setTimeout(type, 300);
    } else {
      setTimeout(type, isDeleting ? 60 : 100);
    }
  }
  type();
}
