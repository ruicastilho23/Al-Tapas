const toggle = document.querySelector('#toggle')
const nav = document.querySelector('nav')
function showMenu(open) {
  toggle.setAttribute('aria-expanded',String(open))
  nav.classList.toggle('open',open)
}
toggle.onclick = () => showMenu(!nav.classList.contains('open'))
document.addEventListener('keydown',e => {
  if(e.key==='Escape' && nav.classList.contains('open')) {showMenu(false);toggle.focus()}
})
document.addEventListener('click',e=>{if(!e.target.closest('header'))showMenu(false)})
const slides = document.querySelectorAll('.gallery img')
let current = 0
document.querySelectorAll('.controls button').forEach((button,i)=>{
  button.onclick=()=>{
    current=(current+(i?1:-1)+slides.length)%slides.length
    slides.forEach((img,j)=>{img.style.opacity=j===current?1:0;img.setAttribute('aria-hidden',String(j!==current))})
    document.querySelector('.controls span').textContent='0'+(current+1)+' / 03'
  }
})
if(location.protocol!=='file:') document.querySelectorAll('a[href*="index.html"]').forEach(a=>a.href=a.href.replace(/index\.html(?=#|$)/,''))
