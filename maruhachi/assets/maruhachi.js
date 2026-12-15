(function(){
  var today=document.querySelectorAll("[data-today]");
  if(today.length){var d=new Date(),w="日月火水木金土"[d.getDay()];
    var s=d.getFullYear()+"年"+(d.getMonth()+1)+"月"+d.getDate()+"日（"+w+"）";
    today.forEach(function(el){el.textContent=s;});}
  var scrub=document.getElementById("scrub");if(!scrub)return;
  var frames=scrub.querySelectorAll(".frame"),final=document.getElementById("scrubFinal"),
      hint=document.getElementById("scrubHint"),bars=scrub.querySelectorAll(".progress b"),n=frames.length;
  function render(){
    var r=scrub.getBoundingClientRect(),total=scrub.offsetHeight-innerHeight;
    var p=total>0?Math.min(1,Math.max(0,-r.top/total)):0;
    var seg=p*n,idx=Math.min(n-1,Math.floor(seg)),frac=seg-idx;
    frames.forEach(function(f,i){
      var o=0;
      if(i===idx)o=1;
      if(i===idx+1)o=frac;
      if(idx===n-1&&i===n-1)o=1;
      f.style.opacity=o;
      var img=f.querySelector("img");
      if(img)img.style.transform="scale("+(1.02+0.1*(i===idx?frac:0))+")";
      var cap=f.querySelector(".cap");
      if(cap)cap.style.opacity=(i===idx&&idx<n-1)?Math.max(0,1-frac*2.2):0;
    });
    var fp=idx===n-1?Math.min(1,frac*1.6+0.25):0;
    if(final){final.style.opacity=fp;final.style.pointerEvents=fp>0.6?"auto":"none";}
    if(hint)hint.style.opacity=p>0.03?0:1;
    bars.forEach(function(b,i){b.style.transform="scaleX("+(i<idx?1:i===idx?frac:0)+")";});
  }
  addEventListener("scroll",function(){requestAnimationFrame(render);},{passive:true});
  addEventListener("resize",render);render();
})();

/* カードがスクロールでふわっと出る */
(function(){
  var cards=document.querySelectorAll(".gcard,.deal,.card");
  if(!cards.length)return;
  if(!("IntersectionObserver" in window)||matchMedia("(prefers-reduced-motion: reduce)").matches)return;
  cards.forEach(function(c,i){c.classList.add("rv");c.style.transitionDelay=((i%4)*70)+"ms";});
  var io=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);
        setTimeout(function(){e.target.style.transitionDelay="0ms";},900);}
    });
  },{threshold:.12,rootMargin:"0px 0px -6% 0px"});
  cards.forEach(function(c){io.observe(c);});
})();
