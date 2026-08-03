// ============================================================
// DBMS Study Portal — interactivity
// ============================================================

document.addEventListener('DOMContentLoaded', () => {

  /* ---------- Topic collapsibles ---------- */
  document.querySelectorAll('.topic-toggle').forEach(btn => {
    btn.addEventListener('click', () => {
      const topic = btn.closest('.topic');
      topic.classList.toggle('open');
      btn.setAttribute('aria-expanded', topic.classList.contains('open'));
    });
  });

  /* ---------- FAQ / exam question accordions ---------- */
  document.querySelectorAll('.qbtn').forEach(btn => {
    btn.addEventListener('click', () => {
      const item = btn.closest('.qitem');
      item.classList.toggle('open');
      btn.setAttribute('aria-expanded', item.classList.contains('open'));
    });
  });

  /* ---------- Sidebar unit expand/collapse ---------- */
  document.querySelectorAll('.nav-unit-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const group = btn.closest('.nav-group');
      const sub = group.querySelector('.nav-sub');
      const isOpen = sub.style.display !== 'none';
      sub.style.display = isOpen ? 'none' : 'flex';
    });
  });

  /* ---------- Mobile sidebar toggle ---------- */
  const menuBtn = document.getElementById('menuBtn');
  const sidebar = document.getElementById('sidebar');
  const overlay = document.getElementById('overlay');

  function openSidebar() {
    sidebar.classList.add('show');
    overlay.classList.add('show');
  }
  function closeSidebar() {
    sidebar.classList.remove('show');
    overlay.classList.remove('show');
  }
  if (menuBtn) menuBtn.addEventListener('click', openSidebar);
  if (overlay) overlay.addEventListener('click', closeSidebar);

  document.querySelectorAll('.nav-sub a').forEach(a => {
    a.addEventListener('click', () => {
      if (window.innerWidth <= 1024) closeSidebar();
    });
  });

  /* ---------- Scroll spy: highlight active link + unit ---------- */
  const sections = Array.from(document.querySelectorAll('.topic, .unit-section'));
  const navLinks = Array.from(document.querySelectorAll('.nav-sub a'));
  const unitBtns = Array.from(document.querySelectorAll('.nav-unit-btn'));

  const spyObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.id;
        navLinks.forEach(a => {
          a.classList.toggle('active-link', a.getAttribute('href') === '#' + id);
        });
      }
    });
  }, { rootMargin: '-15% 0px -70% 0px', threshold: 0 });

  document.querySelectorAll('.topic[id]').forEach(t => spyObserver.observe(t));

  const unitSpyObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const unitId = entry.target.id;
        unitBtns.forEach(b => {
          b.classList.toggle('active-unit', b.dataset.unitTarget === unitId);
        });
      }
    });
  }, { rootMargin: '-10% 0px -80% 0px', threshold: 0 });

  document.querySelectorAll('.unit-section[id]').forEach(u => unitSpyObserver.observe(u));

  /* ---------- Reading progress bar ---------- */
  const progressFill = document.getElementById('progressFill');
  const progressLabel = document.getElementById('progressLabel');

  function updateProgress() {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docHeight > 0 ? Math.min(100, Math.round((scrollTop / docHeight) * 100)) : 0;
    if (progressFill) progressFill.style.width = pct + '%';
    if (progressLabel) progressLabel.textContent = pct + '% read';
  }
  window.addEventListener('scroll', updateProgress, { passive: true });
  updateProgress();

  /* ---------- Back to top button ---------- */
  const toTop = document.getElementById('toTop');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 600) toTop.classList.add('show');
    else toTop.classList.remove('show');
  }, { passive: true });
  if (toTop) {
    toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  }

  /* ---------- Expand all / open first topic of each unit by default ---------- */
  document.querySelectorAll('.unit-section').forEach(unit => {
    const first = unit.querySelector('.topic');
    if (first) {
      first.classList.add('open');
    }
  });

  /* ---------- Search Functionality ---------- */
  const searchInput = document.getElementById('searchInput');
  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      const query = e.target.value.toLowerCase().trim();
      const units = document.querySelectorAll('.unit-section');

      units.forEach(unit => {
        let unitHasVisibleTopic = false;
        const topics = unit.querySelectorAll('.topic');

        topics.forEach(topic => {
          const textContent = topic.textContent.toLowerCase();
          if (textContent.includes(query)) {
            topic.classList.remove('hidden');
            unitHasVisibleTopic = true;
            // Optionally open the topic if there is a search query
            if (query.length > 0) {
               topic.classList.add('open');
            }
          } else {
            topic.classList.add('hidden');
          }
        });

        // Hide unit if no topics match
        if (unitHasVisibleTopic) {
          unit.style.display = '';
        } else {
          unit.style.display = 'none';
        }
      });
      
      // Filter sidebar links
      const navLinks = document.querySelectorAll('.nav-sub li');
      navLinks.forEach(li => {
        if (li.textContent.toLowerCase().includes(query)) {
          li.style.display = '';
        } else {
          li.style.display = 'none';
        }
      });
    });
  }

});
