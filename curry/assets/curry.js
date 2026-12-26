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

/* 今日のルー看板: 日付と曜日で勝手に変わる（開きっぱなしでも日付が変われば切り替わる） */
(function(){
  var ROUX={0:null,1:["バーモントカレー","中辛","箱の裏通りに、普通に作りました"],
    2:["ジャワカレー","中辛","キリッと辛口寄り。大人の火曜日"],
    3:["こくまろカレー","中辛","コク深め。週の真ん中のごほうび"],
    4:["ゴールデンカレー","中辛","スパイスしっかり。昔ながらの洋食屋の味"],
    5:["とろけるカレー","中辛","なめらかで優しい。1週間おつかれさま"],
    6:["バーモントカレー","甘口＆中辛の2鍋","お子様連れの日。甘口の鍋も炊きます"]};
  var last="";
  function apply(){
    var d=new Date(),w="日月火水木金土"[d.getDay()];
    var key=d.getFullYear()+"-"+d.getMonth()+"-"+d.getDate();
    if(key===last)return;last=key;
    var date=d.getFullYear()+"年"+(d.getMonth()+1)+"月"+d.getDate()+"日（"+w+"）";
    document.querySelectorAll("[data-today]").forEach(function(el){el.textContent=date;});
    var r=ROUX[d.getDay()];
    var dateEl=document.getElementById("sbDate"),rouxEl=document.getElementById("sbRoux"),
        noteEl=document.getElementById("sbNote"),stampEl=document.getElementById("sbStamp"),
        labelEl=document.getElementById("sbLabel");
    if(dateEl)dateEl.textContent=date;
    if(r){
      if(labelEl)labelEl.textContent="今日のルーは";
      if(rouxEl)rouxEl.textContent=r[0];
      if(noteEl)noteEl.textContent=r[2];
      if(stampEl){stampEl.textContent=r[1];stampEl.style.display="";}
    }else{
      if(labelEl)labelEl.textContent="看板からのお知らせ";
      if(rouxEl)rouxEl.textContent="本日お休み";
      if(noteEl)noteEl.textContent="お母さんたちも休みます。また月曜日に。";
      if(stampEl)stampEl.style.display="none";
    }
    document.querySelectorAll("[data-dow]").forEach(function(tr){
      var isToday=+tr.getAttribute("data-dow")===d.getDay();
      tr.classList.toggle("today",isToday);
      var chip=tr.querySelector(".today-chip");
      if(isToday&&!chip){chip=document.createElement("span");chip.className="today-chip";
        chip.textContent="今日はこれ";tr.cells[0].appendChild(chip);}
      if(!isToday&&chip)chip.remove();
    });
  }
  apply();setInterval(apply,60000);
})();

/* お問い合わせ: メールアプリを開かず、その場で送る */
(function(){
  var form=document.getElementById("contactForm");if(!form)return;
  form.addEventListener("submit",function(e){
    e.preventDefault();
    var name=document.getElementById("cfName").value.trim(),
        mail=document.getElementById("cfMail").value.trim(),
        kind=document.getElementById("cfKind").value,
        msg=document.getElementById("cfMsg").value.trim(),
        err=document.getElementById("formError"),
        done=document.getElementById("formDone"),
        btn=form.querySelector('button[type="submit"]');
    if(!name||!mail||!msg){err.textContent="お名前・メールアドレス・メッセージを入力してください。";err.classList.add("show");return;}
    err.classList.remove("show");done.classList.remove("show");
    if(btn)btn.disabled=true;
    fetch("https://dx-taro.web.app/api/v1/public/site-contact",{
      method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({source:"curry",name:name,email:mail,
        message:"【"+(form.getAttribute("data-store")||"お母さんのライスカレー")+"へのお問い合わせ】\n種類："+kind+"\n\n"+msg,
        website:""})
    }).then(function(res){
      if(!res.ok)throw new Error("send failed");
      form.reset();done.classList.add("show");
      window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"generate_lead",contact_source:"curry"});
    }).catch(function(){
      err.textContent="送信に失敗しました。時間をおいてもう一度お試しください。";err.classList.add("show");
    }).then(function(){if(btn)btn.disabled=false;});
  });
})();

/* トッピング・シミュレーター（決めた版） */
(function(){
  var btns=document.querySelectorAll('.topping-btn');
  var totalEl=document.getElementById('toppingTotal');
  var noteEl=document.getElementById('toppingNote');
  if(!btns.length||!totalEl) return;
  function update(){
    var total=500,names=[];
    btns.forEach(function(b){ if(b.classList.contains('is-on')){ total+=Number(b.dataset.price||0); names.push(b.dataset.name); }});
    totalEl.textContent=total.toLocaleString('ja-JP');
    if(noteEl) noteEl.textContent=names.length?('ライスカレー 500円 ＋ '+names.join('・')):'ライスカレー 500円のみ。トッピングなしも立派な完成形です。';
  }
  btns.forEach(function(b){ b.addEventListener('click',function(){ b.classList.toggle('is-on'); update(); }); });
})();

/* 物販コーナーの絞り込み（決めた版） */
(function(){
  var filters=document.querySelectorAll('.shop-filter');
  var cards=document.querySelectorAll('.shop-card[data-cat]');
  if(!filters.length||!cards.length) return;
  filters.forEach(function(f){
    f.addEventListener('click',function(){
      filters.forEach(function(x){x.classList.remove('is-on');});
      f.classList.add('is-on');
      var cat=f.dataset.filter;
      cards.forEach(function(c){ c.style.display=(cat==='all'||c.dataset.cat===cat)?'':'none'; });
    });
  });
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
