(() => {
  const toggle = document.querySelector('.menu-toggle');
  const links = document.querySelector('.site-links');
  if (toggle && links) {
    const close = () => { links.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false'); };
    toggle.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    links.addEventListener('click', close);
    document.addEventListener('keydown', event => { if (event.key === 'Escape') close(); });
  }
  const photo = document.querySelector('figure.photo');
  if (photo) {
    const labelViewer = () => photo.querySelectorAll('iframe').forEach(frame => {
      if (!frame.title) frame.title = 'Imran Khan lifting the 1992 Cricket World Cup — Getty Images';
    });
    labelViewer();
    new MutationObserver(labelViewer).observe(photo, { childList: true, subtree: true });
  }
  const dialog = document.querySelector('.art-dialog');
  if (!dialog || !dialog.showModal) return;
  const image = dialog.querySelector('img');
  const caption = dialog.querySelector('p');
  document.querySelectorAll('a.artwork').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      image.src = link.href;
      image.alt = link.querySelector('img').alt;
      caption.textContent = link.closest('figure').querySelector('figcaption').firstChild.textContent;
      dialog.showModal();
    });
  });
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => { if (event.target === dialog) {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  }});
})();
