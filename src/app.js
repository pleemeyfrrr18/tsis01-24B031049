'use strict';
const navIds = ['intro', 'education', 'projects', 'contact'];

function updateMetadata(locale, text) {
  document.documentElement.lang = locale;
  document.title = text.title;
  document.querySelector('.portrait img').alt = text.name;
  document.querySelector('meta[name="description"]').content = text.description;
}

function updateText(text) {
  document.querySelectorAll('[data-text]').forEach(el => { el.textContent = text[el.dataset.text]; });
}

function updateLists(text) {
  document.querySelectorAll('[data-list]').forEach(el => {
    el.replaceChildren(...text[el.dataset.list].map(value => {
      const item = document.createElement('li'); item.textContent = value; return item;
    }));
  });
}

function updateProjects(text) {
  document.querySelectorAll('[data-project]').forEach((el, i) => {
    el.querySelector('h3').textContent = text.projectNames[i];
    el.querySelector('p').textContent = text.projectTexts[i];
  });
}

function updateNavigation(text) {
  document.querySelector('nav').setAttribute('aria-label', text.nav.join(' / '));
  document.querySelectorAll('nav a').forEach(el => {
    const index = navIds.indexOf(el.hash.slice(1));
    if (index !== -1) el.textContent = text.nav[index];
  });
}

function updateLanguageControls(locale) {
  document.querySelectorAll('[data-locale]').forEach(el => el.setAttribute('aria-pressed', String(el.dataset.locale === locale)));
}

function saveLanguage(locale) {
  try { localStorage.setItem('portfolio-language', locale); } catch { /* Storage is optional. */ }
}

function render(locale) {
  if (!Object.hasOwn(CONTENT, locale)) locale = 'ru';
  const text = CONTENT[locale];
  updateMetadata(locale, text);
  updateText(text);
  updateLists(text);
  updateProjects(text);
  updateNavigation(text);
  updateLanguageControls(locale);
  saveLanguage(locale);
}
document.querySelectorAll('[data-locale]').forEach(el => el.addEventListener('click', () => render(el.dataset.locale)));
let initial = 'ru';
try { initial = localStorage.getItem('portfolio-language') || initial; } catch { /* Use default. */ }
render(initial);
document.querySelectorAll('[data-locale]').forEach(el => { el.disabled = false; });
