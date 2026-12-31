/* ============================================================
   EXERCISES
   ============================================================ */
(function () {
  let selectedTile = null;

  function normalize(str) {
    return str.trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  }

  function updateScore(el, correct, total) {
    el.textContent = correct + ' / ' + total;
    el.className = el.className.split(' ')[0];
    if (correct === total) el.classList.add('perfect');
    else if (correct > 0)  el.classList.add('partial');
    else                   el.classList.add('zero');
  }

  // Optional explanations (.ex-why): shown on check, hidden on reset
  function toggleWhy(group, show) {
    group.querySelectorAll('.ex-why').forEach(w => w.classList.toggle('show', show));
  }

  // Comparison cards: repeat the column header inside each cell (shown only when stacked)
  document.querySelectorAll('.vs-card:not(.compact)').forEach(card => {
    const heads = card.querySelectorAll('.vs-header .vs-col-head');
    card.querySelectorAll('.vs-row').forEach(row => {
      row.querySelectorAll('.vs-cell').forEach((cell, i) => {
        if (!heads[i]) return;
        const label = heads[i].cloneNode(true);
        label.classList.add('vs-label');
        cell.prepend(label);
      });
    });
  });

  // View tabs: each button shows the element whose id is in data-view
  document.querySelectorAll('.view-tabs').forEach(bar => {
    const tabs = bar.querySelectorAll('.view-tab');
    tabs.forEach(tab => tab.addEventListener('click', () => {
      tabs.forEach(t => {
        const on = t === tab;
        t.classList.toggle('active', on);
        t.setAttribute('aria-pressed', on);
        document.getElementById(t.dataset.view).hidden = !on;
      });
    }));
  });

  // Tab switching
  document.querySelectorAll('.ex-tab').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.ex-tab').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.ex-panel').forEach(p => p.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('ex-' + btn.dataset.group).classList.add('active');
      if (selectedTile) { selectedTile.classList.remove('selected'); selectedTile = null; }
    });
  });

  // Fill-in exercises
  document.querySelectorAll('.fill-group').forEach(group => {
    group.querySelector('.fill-check').addEventListener('click', () => {
      let correct = 0, total = 0;
      group.querySelectorAll('.fill-item').forEach(item => {
        const input  = item.querySelector('.fill-input');
        const hint   = item.querySelector('.fill-hint');
        // data-answer may list alternatives separated by "|" (e.g. "hablara|hablase")
        const answers = item.dataset.answer.split('|');
        const ok     = answers.some(a => normalize(input.value) === normalize(a));
        input.classList.toggle('correct',   ok);
        input.classList.toggle('incorrect', !ok);
        if (!ok) { hint.textContent = '→ ' + answers.join(' / '); hint.style.display = 'inline-block'; }
        else     { hint.style.display = 'none'; }
        if (ok) correct++;
        total++;
      });
      updateScore(group.querySelector('.fill-score'), correct, total);
      toggleWhy(group, true);
    });

    group.querySelector('.fill-reset').addEventListener('click', () => {
      group.querySelectorAll('.fill-input').forEach(i => { i.value = ''; i.classList.remove('correct','incorrect'); });
      group.querySelectorAll('.fill-hint').forEach(h  => { h.style.display = 'none'; });
      const sc = group.querySelector('.fill-score');
      sc.textContent = '';
      sc.className = 'fill-score';
      toggleWhy(group, false);
    });
  });

  // Multiple-choice exercises
  document.querySelectorAll('.mc-group').forEach(group => {
    group.querySelectorAll('.mc-option').forEach(opt => {
      opt.addEventListener('click', () => {
        const item = opt.closest('.mc-item');
        item.querySelectorAll('.mc-option').forEach(o => o.classList.remove('selected'));
        opt.classList.add('selected');
      });
    });

    group.querySelector('.mc-check').addEventListener('click', () => {
      let correct = 0, total = 0;
      group.querySelectorAll('.mc-item').forEach(item => {
        const answer   = item.dataset.answer;
        const selected = item.querySelector('.mc-option.selected');
        item.querySelectorAll('.mc-option').forEach(o => {
          o.classList.remove('correct', 'incorrect');
          if (o.dataset.value === answer) o.classList.add('correct');
          else if (o === selected)        o.classList.add('incorrect');
        });
        if (selected && selected.dataset.value === answer) correct++;
        total++;
      });
      updateScore(group.querySelector('.mc-score'), correct, total);
      toggleWhy(group, true);
    });

    group.querySelector('.mc-reset').addEventListener('click', () => {
      group.querySelectorAll('.mc-option').forEach(o => o.classList.remove('selected', 'correct', 'incorrect'));
      const sc = group.querySelector('.mc-score');
      sc.textContent = '';
      sc.className = 'mc-score';
      toggleWhy(group, false);
    });
  });

  // Drag & Drop exercises
  document.querySelectorAll('.dnd-group').forEach(group => {
    const bank = group.querySelector('.dnd-bank');

    // HTML5 DnD
    group.addEventListener('dragstart', e => {
      const tile = e.target.closest('.tile');
      if (!tile) return;
      e.dataTransfer.setData('tileId', tile.id);
      tile.classList.add('dragging');
    });

    group.addEventListener('dragend', e => {
      const tile = e.target.closest('.tile');
      if (tile) tile.classList.remove('dragging');
    });

    group.querySelectorAll('.drop-zone').forEach(zone => {
      zone.addEventListener('dragover',  e => { e.preventDefault(); zone.classList.add('over'); });
      zone.addEventListener('dragleave', () => zone.classList.remove('over'));
      zone.addEventListener('drop', e => {
        e.preventDefault();
        zone.classList.remove('over');
        const tile = document.getElementById(e.dataTransfer.getData('tileId'));
        if (!tile) return;
        const existing = zone.querySelector('.tile');
        if (existing && existing !== tile) bank.appendChild(existing);
        zone.appendChild(tile);
      });
    });

    bank.addEventListener('dragover', e => e.preventDefault());
    bank.addEventListener('drop', e => {
      e.preventDefault();
      const tile = document.getElementById(e.dataTransfer.getData('tileId'));
      if (tile) bank.appendChild(tile);
    });

    // Click / tap placement (mobile-friendly)
    group.addEventListener('click', e => {
      const tile = e.target.closest('.tile');
      const zone = e.target.closest('.drop-zone');

      if (tile) {
        if (selectedTile === tile) {
          tile.classList.remove('selected');
          selectedTile = null;
        } else {
          if (selectedTile) selectedTile.classList.remove('selected');
          selectedTile = tile;
          tile.classList.add('selected');
        }
        return;
      }

      if (zone) {
        if (selectedTile) {
          const existing = zone.querySelector('.tile');
          if (existing) bank.appendChild(existing);
          zone.appendChild(selectedTile);
          selectedTile.classList.remove('selected');
          selectedTile = null;
        } else {
          const existing = zone.querySelector('.tile');
          if (existing) bank.appendChild(existing);
        }
      }
    });

    // Check & Reset
    group.querySelector('.dnd-check').addEventListener('click', () => {
      let correct = 0, total = 0;
      group.querySelectorAll('.drop-zone').forEach(zone => {
        const expected = normalize(zone.dataset.answer);
        const tile     = zone.querySelector('.tile');
        const placed   = tile ? normalize(tile.dataset.word) : '';
        zone.classList.remove('correct','incorrect','empty');
        if (placed === expected)  { zone.classList.add('correct');   correct++; }
        else if (placed === '')   { zone.classList.add('empty'); }
        else                      { zone.classList.add('incorrect'); }
        total++;
      });
      updateScore(group.querySelector('.dnd-score'), correct, total);
    });

    group.querySelector('.dnd-reset').addEventListener('click', () => {
      group.querySelectorAll('.drop-zone .tile').forEach(t => bank.appendChild(t));
      group.querySelectorAll('.drop-zone').forEach(z => z.classList.remove('correct','incorrect','empty','over'));
      const sc = group.querySelector('.dnd-score');
      sc.textContent = '';
      sc.className = 'dnd-score';
      if (selectedTile) { selectedTile.classList.remove('selected'); selectedTile = null; }
    });
  });
})();

// Flip cards (100 verbos): Spanish on the front, translation on the back
document.querySelectorAll('.vcard').forEach(card => {
  card.addEventListener('click', () => {
    const flipped = card.classList.toggle('flipped');
    card.setAttribute('aria-pressed', flipped);
    card.querySelector('.vcard-front').setAttribute('aria-hidden', flipped);
    card.querySelector('.vcard-back').setAttribute('aria-hidden', !flipped);
  });
});

function setupSectionNav() {
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.sticky-nav a');
  if (!sections.length || !navLinks.length) return;

  const observer = new IntersectionObserver(
    entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          navLinks.forEach(link => {
            link.classList.toggle('active', link.getAttribute('href') === '#' + entry.target.id);
          });
        }
      });
    },
    { rootMargin: '-20% 0px -65% 0px' }
  );

  sections.forEach(s => observer.observe(s));
}

setupSectionNav();
setupHamburger();
