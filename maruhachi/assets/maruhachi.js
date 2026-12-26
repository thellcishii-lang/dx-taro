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
  function reveal(el,n){
    /* 同時に出てくるものは少しずつ遅らせて、流れるように */
    el.style.transitionDelay=(Math.min(n||0,7)*110)+"ms";
    el.classList.add("in");
    /* 出終わったら遅れを消し、ホバーの動きを通常に戻す */
    setTimeout(function(){el.style.transitionDelay="0ms";},1900);
  }
  function reset(el){
    /* 画面外に出たら隠れた状態に戻す。下→上→下と往復するたびに、
       またふわっと出るようにするため。戻す動き自体は見せない */
    el.style.transition="none";
    el.style.transitionDelay="0ms";
    el.classList.remove("in");
    void el.offsetHeight;
    el.style.transition="";
  }
  /* IntersectionObserverだけに頼らない。プレビュー（iframe）やiPhoneでは
     発火が不安定なことがあるため、スクロール位置で判定して必ず出す。 */
  function sweep(){
    /* 画面の下端ぎりぎりで出すと、勢いよくスクロールした時に
       動きが終わってから目に入る。少し中まで入ってから出す */
    var limit=innerHeight*0.84,n=0;
    els.forEach(function(el){
      var r=el.getBoundingClientRect();
      if(r.bottom<-60||r.top>innerHeight+60){
        /* 完全に画面外（上へ通り過ぎた／下へ戻った）らリセット */
        if(el.classList.contains("in"))reset(el);
      }else if(r.top<limit&&r.bottom>0&&!el.classList.contains("in")){
        reveal(el,n++);
      }
    });
  }
  /* rAFが止まる環境（プレビュー等）でも判定が止まらないよう、時間で間引く */
  var lastSweep=0,sweepTimer=null;
  function queue(){
    var now=Date.now();
    if(now-lastSweep>=50){lastSweep=now;sweep();}
    else if(!sweepTimer){
      sweepTimer=setTimeout(function(){
        sweepTimer=null;lastSweep=Date.now();sweep();
      },60);
    }
  }
  addEventListener("scroll",queue,{passive:true});
  addEventListener("resize",queue);
  addEventListener("load",queue);
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){
      var n=0;
      es.forEach(function(e){
        /* 通知が遅れて届くことがあるので、今の位置で確かめる */
        var r=e.target.getBoundingClientRect();
        if(e.isIntersecting&&r.bottom>0&&r.top<innerHeight*0.84&&
           !e.target.classList.contains("in"))reveal(e.target,n++);
      });
    },{threshold:0,rootMargin:"0px 0px -16% 0px"});
    els.forEach(function(el){io.observe(el);});
  }
  /* スクロール通知を取りこぼす環境（プレビュー等）でも往復で再表示できるよう、
     定期的にも位置を確かめる */
  setInterval(queue,500);
  /* 最初の表示でも、隠れた状態を一度描いてから出す（ふわっと見えるように） */
  requestAnimationFrame(function(){requestAnimationFrame(sweep);});
})();

/* 先着チップ（#claim）: 長いスムーズスクロール中に遅延画像で高さが伸び、
   申し込みカードの手前で止まってしまうため、即時ジャンプ＋再補正にする */
(function(){
  var chip=document.querySelector('.claim-chip');
  var claim=document.getElementById('claim');
  if(!chip||!claim) return;
  chip.addEventListener('click',function(e){
    e.preventDefault();
    try{history.pushState(null,'','#claim');}catch(_){}
    var cancelled=false;
    var cancel=function(){cancelled=true;};
    addEventListener('wheel',cancel,{passive:true,once:true});
    addEventListener('touchmove',cancel,{passive:true,once:true});
    var jump=function(){
      if(cancelled) return;
      var hd=document.querySelector('header');
      var off=(hd?hd.getBoundingClientRect().height:0)+chip.getBoundingClientRect().height+24;
      var y=claim.getBoundingClientRect().top+window.scrollY-off;
      window.scrollTo({top:y,behavior:'instant'});
    };
    jump(); setTimeout(jump,350); setTimeout(jump,900);
  });
})();

/* 先着チップ: ヒーローを過ぎてヘッダーが出たら、ヘッダーの下に隙間を開けて付いてくる */
(function(){
  var chip=document.querySelector('.claim-chip');
  if(!chip) return;
  var header=document.querySelector('header');
  var hero=document.querySelector('.hero, #gyozaScrub, #scrub');
  var parent=chip.parentElement, reserved=false;
  var placeholder=document.createComment('dx-chip-home');
  function render(){
    var follow = hero ? hero.getBoundingClientRect().bottom<=120 : true;
    if(follow){
      if(header){
        document.documentElement.style.setProperty('--dx-chip-top',(header.getBoundingClientRect().height+12)+'px');
      }
      if(!reserved && parent && !chip.classList.contains('claim-chip--scrub')){
        parent.style.minHeight=parent.offsetHeight+'px'; reserved=true;
      }
      /* 変形した親要素の中ではfixedが画面基準にならないため、付いてくる間はbody直下へ */
      if(chip.parentElement!==document.body){
        if(parent) parent.insertBefore(placeholder,chip);
        document.body.appendChild(chip);
      }
    }else{
      if(reserved && parent){
        parent.style.minHeight=''; reserved=false;
      }
      if(placeholder.parentElement){
        placeholder.parentElement.insertBefore(chip,placeholder);
        placeholder.remove();
      }
    }
    chip.classList.toggle('dx-chip-follow',follow);
  }
  var ticking=false;
  function queue(){if(!ticking){ticking=true;requestAnimationFrame(function(){render();ticking=false;});}}
  addEventListener('scroll',queue,{passive:true});
  addEventListener('resize',queue);
  render();
})();
