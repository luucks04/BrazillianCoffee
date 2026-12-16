'use strict';
(() => {
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  const menu = JSON.parse($('#menu-data').textContent);
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  const validCategories = new Set($$('[data-filter]').map(button => button.dataset.filter));
  const hashCategory = () => validCategories.has(location.hash.slice(1)) ? location.hash.slice(1) : 'all';
  let category = hashCategory();
  function filterMenu() {
    const input = $('#menu-search');
    if (!input) return;
    const query = normalize(input.value.trim());
    let count = 0;
    $$('.menu-grid .food-card').forEach(card => {
      const show = (category === 'all' || card.dataset.category === category) && normalize(card.dataset.search).includes(query);
      card.hidden = !show;
      if (show) count++;
    });
    $$('.catalog-section').forEach(section => { section.hidden = !section.querySelector('.catalog-item:not([hidden])'); });
    $('#menu-count').textContent = `${count} ${count === 1 ? 'escolha' : 'escolhas'} na ementa`;
    $('#menu-empty').hidden = count !== 0;
    $$('[data-filter]').forEach(button => {
      const active = button.dataset.filter === category;
      button.classList.toggle('active',active);
      button.setAttribute('aria-pressed',String(active));
    });
  }
  const dialog = $('#food-dialog');
  document.addEventListener('click',event => {
    const button = event.target.closest('button');
    if (!button) return;
    if (button.dataset.filter) {
      category = button.dataset.filter;
      history.replaceState(null,'',location.pathname + location.search + (category === 'all' ? '' : '#' + category));
      filterMenu();
    }
    if (button.dataset.product) {
      const item = menu.find(product => product.id === button.dataset.product);
      if (!item) return;
      $('#food-detail').innerHTML = `<div class="food-detail-art" style="--food-color:${item.color}"><img src="${item.image}" alt="${item.name}, imagem de apresentação" width="1280" height="1280"></div><div class="food-detail-copy"><p class="eyebrow">${item.label} / BRAZILLIAN COFFEE</p><h2 id="food-dialog-title">${item.name}</h2><p>${item.description}</p><p class="detail-note">Confirma os preços e a composição com a equipa do café.<br>Imagem de apresentação.</p><a class="button green" href="visita.html">O nosso cantinho <span aria-hidden="true">↗</span></a></div>`;
      dialog.showModal();
    }
  });
  $('#menu-search')?.addEventListener('input',filterMenu);
  $('#reset-menu')?.addEventListener('click',() => { category = 'all'; history.replaceState(null,'',location.pathname + location.search); $('#menu-search').value = ''; filterMenu(); $('#menu-search').focus(); });
  window.addEventListener('hashchange',() => { category = hashCategory(); filterMenu(); });
  $('.dialog-close').addEventListener('click',() => dialog.close());
  dialog.addEventListener('click',event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  });
  const toggle = $('.menu-toggle');
  function closeMenu() { $('#mobile-nav').hidden = true; toggle.setAttribute('aria-expanded','false'); toggle.setAttribute('aria-label','Abrir menu'); }
  toggle.addEventListener('click',() => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded',String(open)); toggle.setAttribute('aria-label',open ? 'Fechar menu' : 'Abrir menu'); $('#mobile-nav').hidden = !open;
  });
  $$('#mobile-nav a').forEach(link => link.addEventListener('click',closeMenu));
  document.addEventListener('keydown',event => {
    if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { closeMenu(); toggle.focus(); }
  });
  window.matchMedia('(min-width: 761px)').addEventListener('change',event => { if (event.matches) closeMenu(); });
  $('#year').textContent = new Date().getFullYear();
  filterMenu();
})();
