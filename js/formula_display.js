// Both generated outlines use this script. Keep local formula anchors inside
// the portal outline and open the linked reference pages in the full window.
if (window.self !== window.top && window.name === 'portal-outline') {
  document.documentElement.classList.add('embedded-outline');
  const base = document.createElement('base');
  base.target = '_top';
  document.head.append(base);
  for (const anchor of document.querySelectorAll('a[href^="#"]')) {
    anchor.target = '_self';
  }
}

for (const button of document.querySelectorAll('button[data-hide-format]')) {
  const format = button.dataset.hideFormat;
  const body = document.body;

  function isHidden() {
    if (format === 'latex') {
      return getComputedStyle(body).getPropertyValue('--latex-display').trim() === 'none';
    }
    return body.classList.contains('hide-' + format);
  }

  function syncButton() {
    const hidden = isHidden();
    button.classList.toggle('active', hidden);
    button.setAttribute('aria-pressed', String(hidden));
  }

  syncButton();
  button.addEventListener('click', () => {
    const hide = !isHidden();
    if (format === 'latex') {
      body.style.setProperty('--latex-display', hide ? 'none' : 'initial');
      if (!hide && window.MathJax?.typesetPromise) {
        window.MathJax.typesetPromise();
      }
    } else {
      body.classList.toggle('hide-' + format, hide);
    }
    syncButton();
  });
}
