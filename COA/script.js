/* ═══════════════════════════════════════════════════
   COA Study Portal — script.js
═══════════════════════════════════════════════════ */

// ─── Sidebar toggle (mobile) ─────────────────────
function toggleSidebar() {
  const sidebar = document.getElementById('sidebar');
  const overlay = document.getElementById('overlay');
  sidebar.classList.toggle('open');
  if (overlay) overlay.classList.toggle('visible');
}

// ─── Unit nav toggle ─────────────────────────────
function toggleUnit(unitNum) {
  const header = document.querySelector(`[data-unit="${unitNum}"] .nav-unit-header`);
  const topics = document.getElementById(`topics-${unitNum}`);
  if (!header || !topics) return;
  const isOpen = topics.classList.toggle('expanded');
  header.classList.toggle('open', isOpen);
}

// ─── Scroll to section ───────────────────────────
function scrollTo(id) {
  const el = document.getElementById(id);
  if (el) {
    const offset = 24;
    const top = el.getBoundingClientRect().top + window.pageYOffset - offset;
    window.scrollTo({ top, behavior: 'smooth' });
    // Close sidebar on mobile
    if (window.innerWidth <= 1024) {
      document.getElementById('sidebar').classList.remove('open');
      const overlay = document.getElementById('overlay');
      if (overlay) overlay.classList.remove('visible');
    }
  }
  return false;
}

// ─── Overlay (mobile) ────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  // Create overlay
  const overlay = document.createElement('div');
  overlay.className = 'overlay';
  overlay.id = 'overlay';
  overlay.addEventListener('click', toggleSidebar);
  document.body.appendChild(overlay);

  // Open first unit by default
  toggleUnit(1);
  toggleUnit(2);
  toggleUnit(3);
  toggleUnit(4);

  // Active link highlight on scroll
  const sections = document.querySelectorAll('[id]');
  const navLinks = document.querySelectorAll('.nav-topics a');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.id;
        navLinks.forEach(link => {
          link.classList.remove('active');
          const href = link.getAttribute('href');
          if (href === `#${id}`) {
            link.classList.add('active');
          }
        });
      }
    });
  }, {
    rootMargin: '-10% 0px -80% 0px'
  });

  sections.forEach(section => observer.observe(section));

  // Fix all nav link hrefs
  navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const href = link.getAttribute('href');
      if (href && href.startsWith('#')) {
        scrollTo(href.slice(1));
      }
    });
  });
});
