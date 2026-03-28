// ── Global JS utilities ──

// Animate numbers on scroll
const animateNumbers = () => {
  document.querySelectorAll('.counter[data-target]').forEach(el => {
    if (el._animated) return;
    const rect = el.getBoundingClientRect();
    if (rect.top < window.innerHeight) {
      el._animated = true;
      const target = +el.dataset.target;
      let cur = 0;
      const step = Math.max(1, Math.ceil(target / 40));
      const t = setInterval(() => {
        cur = Math.min(cur + step, target);
        el.textContent = cur;
        if (cur >= target) clearInterval(t);
      }, 30);
    }
  });
};
window.addEventListener('scroll', animateNumbers);
animateNumbers();

// Active nav highlight
const path = location.pathname;
document.querySelectorAll('.nav-link').forEach(a => {
  const href = a.getAttribute('href');
  if (href === path || (href !== '/' && path.startsWith(href))) {
    a.classList.add('active');
  }
});
