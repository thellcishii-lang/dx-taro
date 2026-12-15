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

/* スクロールで下から出てくるものは全てふわっと出す */
(function(){
  var els=document.querySelectorAll(
    "header.site,.ticker,"+
    "main .sec-head,main .sec-lead,main section:not(#shiire) .morning,"+
    "main #shiire .morning h3,main #shiire .morning>p,main #shiire .morning li,"+
    "main .note,main .claim,"+
    "main .ima-sec>*,main .season-band-wrap,main .flow-band-wrap,main .owner .photo,main .owner .voice,"+
    "main .faq details,main .neighbors,main .index-list,"+
    "main .gcard,main .deal,main .card,"+
    ".dx-in>*");
  if(!els.length)return;
  if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;
  els.forEach(function(el){el.classList.add("rv");});
  var pending=Array.prototype.slice.call(els);
  function reveal(el,n){
    /* 同時に出てくるものは少しずつ遅らせて、流れるように。
       画面より上へ通り過ぎたもの（アンカーで飛んだ時など）は待たせない */
    var passed=el.getBoundingClientRect().bottom<0;
    el.style.transitionDelay=passed?"0ms":(Math.min(n||0,7)*110)+"ms";
    el.classList.add("in");
    setTimeout(function(){
      el.style.transitionDelay="0ms";
      /* 出終わったら出現用のクラスを外し、ホバーの動きを通常に戻す */
      el.classList.remove("rv","in");
    },1900);
  }
  /* IntersectionObserverだけに頼らない。プレビュー（iframe）やiPhoneでは
     発火が不安定なことがあるため、スクロール位置でも判定して必ず出す。
     画面より上へ通り過ぎたものも、見えないまま残さず出す。 */
  var ticking=false;
  function sweep(){
    ticking=false;
    /* 画面の下端ぎりぎりで出すと、勢いよくスクロールした時に
       動きが終わってから目に入る。少し中まで入ってから出す */
    var limit=innerHeight*0.84,n=0;
    pending=pending.filter(function(el){
      if(el.getBoundingClientRect().top<limit){reveal(el,n++);return false;}
      return true;
    });
  }
  function queue(){if(!ticking){ticking=true;requestAnimationFrame(sweep);}}
  addEventListener("scroll",queue,{passive:true});
  addEventListener("resize",queue);
  addEventListener("load",queue);
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){
      var n=0;
      es.forEach(function(e){
        if(!e.isIntersecting)return;
        reveal(e.target,n++);io.unobserve(e.target);
        pending=pending.filter(function(el){return el!==e.target;});
      });
    },{threshold:0,rootMargin:"0px 0px -16% 0px"});
    els.forEach(function(el){io.observe(el);});
  }
  /* 最初の表示でも、隠れた状態を一度描いてから出す（ふわっと見えるように） */
  requestAnimationFrame(function(){requestAnimationFrame(sweep);});
})();
