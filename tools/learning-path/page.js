(function(){
var d=document.documentElement,b=document.getElementById('th'),mq=window.matchMedia?matchMedia('(prefers-color-scheme: dark)'):null;
function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function set(k,v){try{localStorage.setItem(k,v);}catch(e){}}
function cur(){return d.getAttribute('data-theme')||(mq&&mq.matches?'dark':'light');}
function lab(){b.textContent=cur()==='dark'?'Light':'Dark';}
b.addEventListener('click',function(){var n=cur()==='dark'?'light':'dark';d.setAttribute('data-theme',n);set('theme',n);lab();});lab();
var done={};try{done=JSON.parse(get('lp2-done')||'{}')||{};}catch(e){}
document.querySelectorAll('input[data-s]').forEach(function(c){
  var s=c.getAttribute('data-s');c.checked=!!done[s];
  c.addEventListener('change',function(){if(c.checked)done[s]=1;else delete done[s];set('lp2-done',JSON.stringify(done));});
});
document.querySelectorAll('.pg').forEach(function(p){
  var a=+p.dataset.a,z=+p.dataset.b,n=0;for(var i=a;i<=z;i++)if(done[i])n++;
  if(n)p.textContent='('+n+' of '+(z-a+1)+' done)';
});
document.addEventListener('click',function(e){
  var c=e.target.closest&&e.target.closest('.cp');if(!c)return;
  var t=c.getAttribute('data-p'),o=c.textContent;
  function ok(m){c.textContent=m;setTimeout(function(){c.textContent=o;},1600);}
  function old(){var x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();var r=false;try{r=document.execCommand('copy');}catch(_){}x.remove();ok(r?'Copied':'Could not copy');}
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){ok('Copied');},old);else old();
});
})();
