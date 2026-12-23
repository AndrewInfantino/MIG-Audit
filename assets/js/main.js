(function(){
  var d=document, root=d.documentElement;
  var hdr=d.querySelector('.hdr'), burger=d.querySelector('.burger'), nav=d.getElementById('nav');

  /* sticky header state */
  function onScroll(){ hdr.classList.toggle('scrolled', window.scrollY>12); }
  onScroll(); window.addEventListener('scroll', onScroll, {passive:true});

  /* mobile menu */
  function setMenu(open){
    burger.setAttribute('aria-expanded', open?'true':'false');
    nav.classList.toggle('open', open); hdr.classList.toggle('menu', open);
  }
  burger.addEventListener('click', function(){ setMenu(burger.getAttribute('aria-expanded')!=='true'); });
  nav.addEventListener('click', function(e){ if(e.target.closest('a')) setMenu(false); });
  d.addEventListener('keydown', function(e){ if(e.key==='Escape') setMenu(false); });

  /* remember chosen language */
  d.querySelectorAll('.lang a').forEach(function(a){
    a.addEventListener('click', function(){ try{ localStorage.setItem('mig-lang', a.getAttribute('hreflang')); }catch(e){} });
  });

  /* scroll reveal */
  var rv=[].slice.call(d.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} }); },{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(el){ io.observe(el); });
  } else rv.forEach(function(el){ el.classList.add('in'); });

  /* count-up numbers */
  function countUp(el){
    var end=parseFloat(el.getAttribute('data-count')), dur=1400, t0=null;
    if(matchMedia('(prefers-reduced-motion:reduce)').matches){ el.textContent=end; return; }
    function step(t){ if(!t0) t0=t; var p=Math.min((t-t0)/dur,1), v=Math.round(end*(1-Math.pow(1-p,3))); el.textContent=v; if(p<1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  var cs=[].slice.call(d.querySelectorAll('[data-count]'));
  if('IntersectionObserver' in window){
    var co=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ countUp(e.target); co.unobserve(e.target);} }); },{threshold:.6});
    cs.forEach(function(el){ co.observe(el); });
  } else cs.forEach(function(el){ el.textContent=el.getAttribute('data-count'); });

  /* forms: real AJAX submit through FormSubmit -> andrewinfantino@gmail.com */
  d.querySelectorAll('form[data-ajax]').forEach(function(form){
    var status=form.querySelector('.status')||form.parentNode.querySelector('.status'), btn=form.querySelector('button[type=submit]');
    var label=btn.textContent;
    function say(kind,html){ status.className='status '+kind; status.innerHTML=html; }
    form.addEventListener('submit', function(e){
      e.preventDefault();
      if(!form.checkValidity()){ form.reportValidity(); return; }
      var data={}; new FormData(form).forEach(function(v,k){ data[k]=v; });
      if(data._honey){ return; }                         /* bots */
      btn.disabled=true; btn.textContent=form.getAttribute('data-sending'); say('wait','<i class="spin"></i>'+form.getAttribute('data-sending'));
      var done=false, shown=false;
      /* The mail service can take a while to answer, so after a short "sending" moment we confirm to the
         visitor right away and let the request finish in the background. If it really fails, we say so. */
      function showOk(){ if(shown) return; shown=true; form.reset(); say('ok', form.getAttribute('data-ok')); btn.disabled=false; btn.textContent=label; }
      var quick=setTimeout(showOk, 1400);
      function fail(){ done=true; clearTimeout(quick); shown=true; say('err', form.getAttribute('data-err')); btn.disabled=false; btn.textContent=label; }
      var ctrl=('AbortController' in window)?new AbortController():null;
      var timer=setTimeout(function(){ if(ctrl) ctrl.abort(); }, 120000);
      fetch(form.getAttribute('data-endpoint'),{
        method:'POST', headers:{'Content-Type':'application/json','Accept':'application/json'},
        body:JSON.stringify(data), signal:ctrl?ctrl.signal:undefined, keepalive:false
      }).then(function(r){ return r.json().catch(function(){ return {success:r.ok}; }); })
      .then(function(j){
        if(j && (j.success===false || j.success==='false')) throw new Error(j.message||'failed');
        done=true; clearTimeout(quick); showOk();
      }).catch(function(){ fail(); })
      .finally(function(){ clearTimeout(timer); });
    });
  });
})();
