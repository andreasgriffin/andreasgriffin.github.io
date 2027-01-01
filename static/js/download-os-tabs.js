(() => {
  const tablist = document.getElementById('download-os-tabs');
  if (!tablist) return;

  const tabs = Array.from(tablist.querySelectorAll('[role="tab"]'));
  const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')));
  if (panels.some(panel => !panel)) return;

  function selectTab(index, focus = false) {
    tabs.forEach((tab, i) => {
      const active = i === index;
      tab.classList.toggle('active', active);
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[i].hidden = !active;
    });
    if (focus) tabs[index].focus();
  }

  function selectAndUpdateUrl(index, focus = false) {
    selectTab(index, focus);
    const hash = `#${tabs[index].getAttribute('aria-controls').replace(/^download-/, '')}`;
    if (location.hash !== hash) history.pushState(null, '', hash);
  }

  function normalizeDownloadHash(hash) {
    return hash.replace(/^#download-/, '#');
  }

  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => selectAndUpdateUrl(index));
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectAndUpdateUrl(next, true);
    });
  });

  const ua = navigator.userAgent || '';
  const platform = navigator.userAgentData?.platform || navigator.platform || '';
  let detected = '';
  if (/android/i.test(ua)) detected = 'android';
  else if (/iphone|ipod/i.test(ua)) detected = '';
  else if (/ipad/i.test(ua) || (/mac/i.test(platform) && navigator.maxTouchPoints > 1)) detected = 'macos';
  else if (/windows/i.test(platform + ' ' + ua)) detected = 'windows';
  else if (/mac/i.test(platform + ' ' + ua)) detected = 'macos';
  else if (/linux/i.test(platform + ' ' + ua)) detected = 'linux';

  const detectedIndex = tabs.findIndex(tab => tab.id === `download-${detected}-tab`);
  const defaultIndex = detectedIndex < 0 ? 0 : detectedIndex;
  function selectFromUrl() {
    const hash = normalizeDownloadHash(location.hash);
    const index = tabs.findIndex(tab => `#${tab.getAttribute('aria-controls').replace(/^download-/, '')}` === hash);
    if (index >= 0) selectTab(index);
    else if (!location.hash) selectTab(defaultIndex);
  }
  selectTab(defaultIndex);
  selectFromUrl();
  window.addEventListener('hashchange', selectFromUrl);
  window.addEventListener('popstate', selectFromUrl);
  tablist.hidden = false;
  tablist.style.removeProperty('display');
})();
