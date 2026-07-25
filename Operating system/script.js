/* ===========================
   OS Study Portal — script.js
   =========================== */

// ── Sidebar Toggle ──
function openSidebar() {
  document.getElementById('sidebar').classList.add('open');
  document.getElementById('overlay').classList.add('active');
  document.body.style.overflow = 'hidden';
}

function closeSidebar() {
  document.getElementById('sidebar').classList.remove('open');
  document.getElementById('overlay').classList.remove('active');
  document.body.style.overflow = '';
}

// ── Unit Accordion ──
function toggleUnit(id) {
  const sub = document.getElementById(id);
  const chev = document.getElementById('chev-' + id);
  const isOpen = sub.classList.contains('open');
  sub.classList.toggle('open', !isOpen);
  chev.classList.toggle('open', !isOpen);
}

// Open first unit by default
document.addEventListener('DOMContentLoaded', () => {
  toggleUnit('u1');
});

// ── Collapsible Sections ──
function toggleCollapse(el) {
  const body = el.nextElementSibling;
  const isOpen = body.classList.contains('open');
  body.classList.toggle('open', !isOpen);
  el.classList.toggle('active', !isOpen);
}

// ── Scroll Progress ──
function updateProgress() {
  const scrollTop = window.scrollY;
  const docHeight = document.documentElement.scrollHeight - window.innerHeight;
  const progress = docHeight > 0 ? Math.round((scrollTop / docHeight) * 100) : 0;
  const fill = document.getElementById('progress-fill');
  const text = document.getElementById('progress-text');
  if (fill) fill.style.width = progress + '%';
  if (text) text.textContent = progress + '% read';
}

window.addEventListener('scroll', updateProgress, { passive: true });

// ── Active Nav Link on Scroll ──
const sections = document.querySelectorAll('[id^="u"]');
const navLinks = document.querySelectorAll('.nav-link');

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const id = entry.target.id;
      navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + id) {
          link.classList.add('active');
          // Auto-open the parent unit nav
          const sub = link.closest('.nav-sub');
          if (sub && !sub.classList.contains('open')) {
            sub.classList.add('open');
            const unitId = sub.id;
            const chev = document.getElementById('chev-' + unitId);
            if (chev) chev.classList.add('open');
          }
        }
      });
    }
  });
}, { rootMargin: '-10% 0px -80% 0px', threshold: 0 });

sections.forEach(s => observer.observe(s));

// ── Close sidebar on nav link click (mobile) ──
navLinks.forEach(link => {
  link.addEventListener('click', () => {
    if (window.innerWidth <= 1024) closeSidebar();
  });
});

// ── Keyboard shortcut: / to focus search (future) ──
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closeSidebar();
});