'use strict';
const toggle=document.querySelector('.menu-toggle'), nav=document.querySelector('.nav-links');
if(toggle&&nav){
  toggle.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));});
  nav.addEventListener('click',e=>{if(e.target.closest('a')){nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');}});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.focus();}});
}
const filters=[...document.querySelectorAll('.filter')], search=document.querySelector('.search'), cards=[...document.querySelectorAll('.project-card')];
let active='all';
function filterCards(){const q=(search?.value||'').trim().toLocaleLowerCase();let visible=0;cards.forEach(card=>{const show=(active==='all'||card.dataset.categories.split(',').includes(active))&&(!q||((card.textContent+' '+card.dataset.keywords).toLocaleLowerCase().includes(q)));card.hidden=!show;if(show)visible++;});const empty=document.querySelector('.empty');if(empty)empty.hidden=visible!==0;const result=document.querySelector('#results');if(result)result.textContent='顯示 '+visible+' 個專案';}
filters.forEach(button=>button.addEventListener('click',()=>{active=button.dataset.filter;filters.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));filterCards();}));
search?.addEventListener('input',filterCards);
