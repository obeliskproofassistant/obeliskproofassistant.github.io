// The HTML links to the build record also work from disk without JavaScript.
async function linkPedestalSources() {
  const links = document.querySelectorAll('a[data-build-source]');
  if (!links.length) return;
  const response = await fetch(links[0].href);
  if (!response.ok) return;
  const build = await response.json();
  for (const link of links) {
    const source = build.pedestal_sources?.[link.dataset.buildSource];
    if (source) {
      const line = link.dataset.sourceLine;
      link.href = line ? source + '#L' + line : source;
    }
  }
}

linkPedestalSources().catch(() => {});
