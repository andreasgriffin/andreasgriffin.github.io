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

  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => selectTab(index));
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      else if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectTab(next, true);
    });
  });

  const ua = navigator.userAgent || '';
  const platform = navigator.userAgentData?.platform || navigator.platform || '';
  let detected = '';
  if (/android/i.test(ua)) detected = 'android';
  else if (/iphone|ipad|ipod/i.test(ua) || (/mac/i.test(platform) && navigator.maxTouchPoints > 1)) detected = '';
  else if (/windows/i.test(platform + ' ' + ua)) detected = 'windows';
  else if (/mac/i.test(platform + ' ' + ua)) detected = 'macos';
  else if (/linux/i.test(platform + ' ' + ua)) detected = 'linux';

  if (location.hash === '#download-windows') detected = 'windows';
  const index = tabs.findIndex(tab => tab.id === `download-${detected}-tab`);
  selectTab(index < 0 ? 0 : index);
  tablist.hidden = false;
  tablist.style.removeProperty('display');
})();
