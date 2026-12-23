// 081-heart-keepsake
(function(){
  if (!document.querySelector('.be-081-heart-keepsake')) return;
  try {
const b=document.querySelector(".be-081-heart-keepsake");b.setAttribute("aria-pressed","false");b.addEventListener("click",()=>{const t=b.getAttribute("aria-pressed")==="true";b.setAttribute("aria-pressed",String(!t));b.querySelector(".be-label").textContent=t?"Love it":"Loved";});
  } catch (e) {}
})();

// 090-golden-bell
(function(){
  if (!document.querySelector('.be-090-golden-bell')) return;
  try {
const b=document.querySelector(".be-090-golden-bell");b.setAttribute("aria-pressed","false");b.addEventListener("click",()=>{const t=b.getAttribute("aria-pressed")==="true";b.setAttribute("aria-pressed",String(!t));b.querySelector(".be-label").textContent=t?"Subscribe":"Subscribed";});
  } catch (e) {}
})();