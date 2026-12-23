// 005-halo-power
(function(){
  if (!document.querySelector('.be-005-halo-power')) return;
  try {
const b=document.querySelector(".be-005-halo-power");b.setAttribute("aria-pressed","false");b.addEventListener("click",()=>b.setAttribute("aria-pressed",String(b.getAttribute("aria-pressed")!=="true")));
  } catch (e) {}
})();

// 008-phosphor-copy
(function(){
  if (!document.querySelector('.be-008-phosphor-copy')) return;
  try {
const b=document.querySelector(".be-008-phosphor-copy");b.addEventListener("click",async()=>{try{await navigator.clipboard.writeText("Button Evolution");b.querySelector(".be-label").textContent="Copied";setTimeout(()=>b.querySelector(".be-label").textContent="Copy",950)}catch{b.querySelector(".be-label").textContent="Copy unavailable"}});
  } catch (e) {}
})();