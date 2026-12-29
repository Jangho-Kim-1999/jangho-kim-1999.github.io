(() => {
  const clips = [...document.querySelectorAll('video[data-loop]')];
  if (clips.length) {
    const toggle = document.querySelector('.motion');
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
    let play = !reduce.matches && !navigator.connection?.saveData;
    const visible = new Set();
    const update = () => {
      toggle.toggleAttribute('data-stopped', !play);
      toggle.textContent = play ? 'Pause videos' : 'Play videos';
      for (const video of clips) {
        if (!play || document.hidden || !visible.has(video)) video.pause();
        else video.play().catch(error => {
          if (error.name === 'NotAllowedError') {
            play = false;
            update();
          }
        });
      }
    };
    if ('IntersectionObserver' in window) {
      const obs = new IntersectionObserver(items => {
        for (const item of items) {
          if (item.isIntersecting) visible.add(item.target);
          else visible.delete(item.target);
        }
        update();
      },{ threshold: .1 });
      clips.forEach(video => obs.observe(video));
    } else clips.forEach(video => visible.add(video));
    toggle.hidden = false;
    toggle.addEventListener('click',() => {play = !play; update()});
    document.addEventListener('visibilitychange', update);
    update();
  }
  const menu = document.querySelector('.filters');
  if (menu) {
    const rows = document.querySelectorAll('.paperlist .citation');
    menu.hidden = false;
    menu.addEventListener('click', event => {
      const target = event.target.closest('[data-filter]');
      if (!target) return;
      menu.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === target)));
      rows.forEach(row => {row.hidden = target.dataset.filter !== 'All' && row.dataset.topic !== target.dataset.filter});
    });
  }
  document.querySelectorAll('button.copy').forEach(btn => {
    if (!navigator.clipboard?.writeText) return;
    btn.hidden = false;
    btn.addEventListener('click', async () => {
      const pre = btn.previousElementSibling;
      try {
        await navigator.clipboard.writeText(pre.textContent);
        btn.textContent = 'Copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(pre);
        const selection = getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        btn.textContent = 'Text selected';
      }
      setTimeout(()=>btn.textContent='Copy BibTeX',2000);
    });
  });
})();
