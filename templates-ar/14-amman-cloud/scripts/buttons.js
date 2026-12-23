// 092-carbon-mode-switch
(function(){
  if (!document.querySelector('.be-092-carbon-mode-switch')) return;
  try {
const b=document.querySelector(".be-092-carbon-mode-switch");b.setAttribute("aria-pressed","false");b.addEventListener("click",()=>{const t=b.getAttribute("aria-pressed")==="true";b.setAttribute("aria-pressed",String(!t));});
  } catch (e) {}
})();

// 097-bookmark-badge
(function(){
  if (!document.querySelector('.be-097-bookmark-badge')) return;
  try {
const b=document.querySelector(".be-097-bookmark-badge");b.setAttribute("aria-pressed","false");b.addEventListener("click",()=>{const t=b.getAttribute("aria-pressed")==="true";b.setAttribute("aria-pressed",String(!t));b.querySelector(".be-label").textContent=t?"Save":"Saved";});
  } catch (e) {}
})();