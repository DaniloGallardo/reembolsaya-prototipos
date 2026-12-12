function go(id){document.querySelectorAll('.view').forEach(v=>v.classList.toggle('on',v.id===id));const v=document.getElementById(id);if(v)v.scrollTop=0;const t=v&&v.dataset.title;if(t){const e=document.getElementById('apptitle');if(e)e.textContent=t}const ab=document.getElementById('appbar');if(ab)ab.style.display=(v&&v.dataset.noapp!==undefined)?'none':'flex';const b=v&&v.dataset.back;const bb=document.getElementById('backbtn');if(bb){bb.style.visibility=b?'visible':'hidden';bb.onclick=()=>go(b)}}
function toast(msg,ms){const t=document.getElementById('toast');if(!t)return;t.querySelector('span').textContent=msg;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),ms||2600)}
function modal(id,on){document.getElementById(id).classList.toggle('on',on!==false)}
function $(s){return document.querySelector(s)}
function $$(s){return [...document.querySelectorAll(s)]}
function soles(n){return 'S/ '+n.toLocaleString('es-PE',{minimumFractionDigits:2,maximumFractionDigits:2})}
document.addEventListener('click',e=>{const c=e.target.closest('[data-go]');if(c)go(c.dataset.go)});

document.addEventListener('DOMContentLoaded',()=>{const v=document.querySelector('.view.on');if(v)go(v.id)});
