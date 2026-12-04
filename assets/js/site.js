/* Forjaz — comportamiento mínimo del sitio (sin dependencias, sin analítica). */
(function(){
  'use strict';
  var $=function(s,r){return (r||document).querySelector(s)};
  var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};

  // menú móvil
  var burger=$('.fh-burger'), links=$('.fh-links');
  if(burger&&links){
    burger.addEventListener('click',function(){
      var o=links.classList.toggle('open'); burger.setAttribute('aria-expanded',o);
    });
    $$('a',links).forEach(function(a){a.addEventListener('click',function(){links.classList.remove('open');burger.setAttribute('aria-expanded','false')})});
  }

  // brasas del héroe
  var em=$('.embers');
  if(em&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    for(var i=0;i<26;i++){
      var s=document.createElement('i');
      s.style.left=(Math.random()*100)+'%';
      s.style.setProperty('--dx',((Math.random()-.5)*160)+'px');
      s.style.animationDuration=(7+Math.random()*9)+'s';
      s.style.animationDelay=(-Math.random()*14)+'s';
      var z=2+Math.random()*3; s.style.width=s.style.height=z+'px';
      em.appendChild(s);
    }
  }

  // aparición suave
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08});
    $$('.reveal').forEach(function(el){io.observe(el)});
  } else { $$('.reveal').forEach(function(el){el.classList.add('in')}); }

  // visor de capturas
  var lb=document.createElement('div');
  lb.id='fh-lb'; lb.hidden=true; lb.setAttribute('role','dialog'); lb.setAttribute('aria-modal','true');
  lb.innerHTML='<img alt=""><p></p><div class="b"><button class="btn small iron" data-a="prev">‹ Anterior</button><button class="btn small iron" data-a="next">Siguiente ›</button><button class="btn small" data-a="close">Cerrar</button></div>';
  document.body.appendChild(lb);
  var lbi=$('img',lb), lbp=$('p',lb), group=[], idx=0;
  function show(i){idx=(i+group.length)%group.length;var im=$('img',group[idx]);lbi.src=im.getAttribute('data-full')||im.currentSrc||im.src;lbi.alt=im.alt;lbp.textContent=im.alt||''}
  function open(el){
    var scope=el.closest('[data-gallery]')||document;
    group=$$('.shot',scope); idx=group.indexOf(el); lb.hidden=false; document.body.style.overflow='hidden'; show(idx); $('[data-a=close]',lb).focus();
  }
  function close(){lb.hidden=true;lbi.removeAttribute('src');document.body.style.overflow=''}
  document.addEventListener('click',function(e){
    var sh=e.target.closest&&e.target.closest('.shot');
    if(sh&&!lb.contains(sh)){e.preventDefault();open(sh);return}
    var a=e.target.getAttribute&&e.target.getAttribute('data-a');
    if(a==='close'||e.target===lb)close(); else if(a==='prev')show(idx-1); else if(a==='next')show(idx+1);
  });
  document.addEventListener('keydown',function(e){
    if(lb.hidden)return;
    if(e.key==='Escape')close(); else if(e.key==='ArrowLeft')show(idx-1); else if(e.key==='ArrowRight')show(idx+1);
  });

  // música: solo con botón, nunca automática
  var cur=null;
  $$('.track').forEach(function(t){
    var btn=$('.play',t), bar=$('.bar i',t), au=null;
    btn.addEventListener('click',function(){
      if(!au){au=new Audio(t.getAttribute('data-src'));au.preload='none';au.loop=false;
        au.addEventListener('timeupdate',function(){if(au.duration)bar.style.width=(100*au.currentTime/au.duration)+'%'});
        au.addEventListener('ended',function(){btn.setAttribute('aria-pressed','false');btn.textContent='▶';bar.style.width='0'});
        t._au=au;}
      if(cur&&cur!==t){cur._au.pause();var b=$('.play',cur);b.setAttribute('aria-pressed','false');b.textContent='▶'}
      if(au.paused){au.play();btn.setAttribute('aria-pressed','true');btn.textContent='❚❚';cur=t}
      else{au.pause();btn.setAttribute('aria-pressed','false');btn.textContent='▶'}
    });
  });

  // «Ver el tráiler» baja hasta él y lo pone en marcha
  var tv=$('#trailer video');
  if(tv)$$('a[href$="#trailer"]').forEach(function(a){a.addEventListener('click',function(){tv.play().catch(function(){})})});

  // última versión (lee /changelog/latest.json)
  var uv=$('#ultima-version');
  if(uv){
    fetch('/changelog/latest.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(v){
      var a=document.createElement('a');a.href='/changelog/#'+v.anchor;
      a.textContent='Última versión: '+v.version+(v.build?' (build '+v.build+')':'')+' · '+v.date;
      uv.appendChild(a);uv.hidden=false;
    }).catch(function(){});
  }

  // últimos avances (lee /avances/reports.json)
  var box=$('#ultimos');
  if(box){
    fetch('/avances/reports.json',{cache:'no-cache'}).then(function(r){return r.json()}).then(function(list){
      box.innerHTML='';
      list.slice().sort(function(a,b){return a.order<b.order?1:-1}).slice(0,3).forEach(function(r){
        var a=document.createElement('a');a.className='card';a.href='/avances/'+r.slug+'/';
        a.innerHTML='<div class="im" style="background-image:url('+(r.cover.charAt(0)==='/'?r.cover:'/avances/'+r.slug+'/'+r.cover)+')"><span class="status '+(r.status==='curso'?'curso':'ok')+'">'+(r.status==='curso'?'en curso':'cerrado')+'</span></div><div class="tx"><span class="date"></span><h3></h3><p></p></div>';
        $('.date',a).textContent=r.date;$('h3',a).textContent=r.title;$('p',a).textContent=r.summary;
        box.appendChild(a);
      });
    }).catch(function(){box.innerHTML='<p>Consulta la sección <a href="/avances/">Avances</a>.</p>'});
  }
})();
