/* ---- chunk 0 ---- */
(function(){
try{
function cafeTab(btn,key){['drink','food','sweets'].forEach(function(k){document.getElementById('cafe-'+k).hidden=k!==key});btn.parentNode.querySelectorAll('button').forEach(function(b){b.style.background='#fff';b.style.color='#8a5a2b'});btn.style.background='#8a5a2b';btn.style.color='#fff'}
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 1 ---- */
(function(){
try{
(function(){var f=document.getElementById("seqFrame");if(!f)return;var shots=f.querySelectorAll(".shot"),bars=f.querySelectorAll(".seq-bars i b"),labels=[["一 ― 全体", "膳の全体から始まる"], ["二 ― 斜めのアップ", "一品へ、斜めから寄る"], ["三 ― 回り込む", "回り込みながら近付く"], ["四 ― 断面のアップ", "最後は断面まで"]],i=0;function show(n){shots.forEach(function(s,k){s.classList.toggle("on",k===n);var img=s.querySelector("img");img.style.animation="none";void img.offsetWidth;img.style.animation="";});bars.forEach(function(b,k){b.style.transition="none";b.style.transform="scaleX("+(k<n?1:0)+")";if(k===n){void b.offsetWidth;b.style.transition="transform 4.2s linear";b.style.transform="scaleX(1)";}});document.getElementById("seqStep").textContent=labels[n][0];document.getElementById("seqName").textContent=labels[n][1];}show(0);setInterval(function(){if(!f.offsetParent)return;i=(i+1)%shots.length;show(i);},4200);})();
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 2 ---- */
(function(){
try{
(function(){var t=document.getElementById("rmTrack");if(!t)return;t.querySelectorAll("[data-rm-clone]").forEach(function(c){c.remove();});var orig=Array.prototype.slice.call(t.querySelectorAll(".rm-card"));orig.forEach(function(c){var cl=c.cloneNode(true);cl.setAttribute("data-rm-clone","1");t.appendChild(cl);});var cards=t.querySelectorAll(".rm-card"),idx=0,timer;function center(){if(!t.clientWidth)return;var c=t.scrollLeft+t.clientWidth/2,best=0,bd=1e9;cards.forEach(function(card,i){var mid=card.offsetLeft+card.offsetWidth/2,d=Math.abs(mid-c);if(d<bd){bd=d;best=i;}});cards.forEach(function(card,i){card.classList.toggle("center",i===best);});idx=best;}function go(i,smooth){var card=cards[i];t.scrollTo({left:card.offsetLeft-(t.clientWidth-card.offsetWidth)/2,behavior:smooth===false?"auto":"smooth"});}t.addEventListener("scroll",function(){requestAnimationFrame(center);},{passive:true});function step(){if(!t.clientWidth||!t.offsetParent)return;if(idx>=orig.length){go(idx-orig.length,false);setTimeout(function(){go(idx-orig.length+1);},60);}else{go(idx+1);}}function auto(){timer=setInterval(step,3500);}t.addEventListener("pointerdown",function(){clearInterval(timer);setTimeout(auto,6000);});var started=false;var boot=setInterval(function(){if(started||!t.clientWidth||!t.offsetParent)return;started=true;clearInterval(boot);go(0,false);center();auto();},300);})();
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 3 ---- */
(function(){
try{

        (function () {
          var view = document.getElementById("view-market");
          if (!view) return;
          // ページ内アンカー（元の単体デモの #tokubai 等）は、一覧のハッシュルーターと衝突しないようスクロールで再現
          Array.prototype.forEach.call(view.querySelectorAll("[data-mkto]"), function (a) {
            a.addEventListener("click", function (ev) {
              var t = document.getElementById(a.getAttribute("data-mkto"));
              if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
            });
          });
          // クーポン受け取り（元のデモと同じ挙動）
          Array.prototype.forEach.call(view.querySelectorAll("[data-mkcoupon]"), function (card) {
            var btn = card.querySelector(".mk-c-btn");
            if (!btn) return;
            btn.addEventListener("click", function () {
              card.classList.add("mk-got");
              btn.textContent = "受け取り済み — レジでご提示ください";
            });
          });
          // プッシュ通知（デモ）
          var pushBtn = document.getElementById("mkPushBtn");
          var pushStatus = document.getElementById("mkPushStatus");
          var subscribed = false;
          if (pushBtn && pushStatus) pushBtn.addEventListener("click", function () {
            subscribed = !subscribed;
            if (subscribed) {
              pushBtn.textContent = "通知を受け取り中（タップで停止）";
              pushStatus.textContent = "登録しました。明日の朝8:50、「本日の特売」が届きます。";
              var list = document.getElementById("mkNotifList");
              if (list) {
                var n = document.createElement("div");
                n.className = "mk-notif mk-fresh";
                n.innerHTML = '<span class="mk-n-ic"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg></span>' +
                  '<div class="mk-n-body"><div class="mk-n-app"><span>まるごと市場ひだまり</span><span>たった今</span></div>' +
                  '<div class="mk-n-title">通知をONにしました</div>' +
                  '<div class="mk-n-text">毎朝8:50に「本日の特売」、今夜22時に明日のクーポンをお知らせします。</div></div>';
                list.insertBefore(n, list.firstChild);
              }
            } else {
              pushBtn.textContent = "プッシュ通知を受け取る";
              pushStatus.textContent = "通知を停止しました。またいつでも再登録できます。";
            }
          });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 4 ---- */
(function(){
try{

        (function () {
          var view = document.getElementById("view-roadside");
          if (!view) return;
(function(){
"use strict";
var PAGES = [
  {id:"top", label:"トップ", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11 L12 4 L21 11 M5 10 V20 H19 V10"/></svg>'},
  {id:"facilities", label:"施設案内", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21 V8 L12 3 L20 8 V21 M9 21 V14 H15 V21"/></svg>'},
  {id:"market", label:"直売所", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9 L5.5 4 H18.5 L20 9 M4 9 H20 M4 9 V20 H20 V9 M9 20 V13 H15 V20"/></svg>'},
  {id:"food", label:"お食事", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 3 V10 M9 3 V10 M7 3 V21 M7 10 V21 M16 3 C14 6 14 9 16 11 V21 M16 3 V11"/></svg>'},
  {id:"goods", label:"特産品", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8 H20 L19 20 H5 Z M8 8 C8 5 10 3 12 3 C14 3 16 5 16 8"/></svg>'},
  {id:"events", label:"イベント・体験", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10 H21 M8 3 V7 M16 3 V7"/></svg>'},
  {id:"news", label:"お知らせ", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5 H20 V19 H4 Z M8 9 H16 M8 13 H16 M8 17 H13"/></svg>'},
  {id:"access", label:"アクセス", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21 C12 21 5 14.5 5 9.5 A7 7 0 1 1 19 9.5 C19 14.5 12 21 12 21 Z"/><circle cx="12" cy="9.5" r="2.6"/></svg>'},
  {id:"contact", label:"お問い合わせ", icon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7 L12 13 L21 7"/></svg>'}
];
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}

/* ---------- navigation ---------- */
function go(id){
  if(!view.querySelector('.gpage[data-gpage="'+id+'"]')) id="top";
  closeSheet();
  location.hash="#/base/roadside"+(id==="top"?"":"/"+id);
}
function buildNav(){
  var topNav=$("#roadside-topNav"), footNav=$("#roadside-footNav"), sheetNav=$("#roadside-sheetNav"), tabbar=$("#roadside-tabbar");
  PAGES.forEach(function(p){
    var b=document.createElement("button"); b.textContent=p.label; b.setAttribute("data-nav",p.id); b.addEventListener("click",function(){go(p.id)}); topNav.appendChild(b);
    var f=document.createElement("button"); f.textContent=p.label; f.addEventListener("click",function(){go(p.id)}); footNav.appendChild(f);
    var s=document.createElement("button"); s.innerHTML="<span>"+p.label+"</span><span aria-hidden='true'>→</span>"; s.addEventListener("click",function(){go(p.id)}); sheetNav.appendChild(s);
  });
  var tabIds=["top","market","food","events"];
  tabIds.forEach(function(id){
    var p=PAGES.filter(function(x){return x.id===id})[0];
    var b=document.createElement("button"); b.setAttribute("data-nav",id);
    b.innerHTML=p.icon+"<span>"+p.label+"</span>";
    b.addEventListener("click",function(){go(id)}); tabbar.appendChild(b);
  });
  var more=document.createElement("button");
  more.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7 H20 M4 12 H20 M4 17 H20"/></svg><span>メニュー</span>';
  more.addEventListener("click",openSheet); tabbar.appendChild(more);
  $$("[data-go]").forEach(function(el){ el.addEventListener("click",function(e){ e.preventDefault(); go(el.getAttribute("data-go")); }); });
}
var sheet=$("#roadside-sheet");
function openSheet(){ sheet.classList.add("roadside-open"); sheet.setAttribute("aria-hidden","false"); }
function closeSheet(){ sheet.classList.remove("roadside-open"); sheet.setAttribute("aria-hidden","true"); }
$("#roadside-sheetBg").addEventListener("click",closeSheet);
$("#roadside-sheetClose").addEventListener("click",closeSheet);

/* ---------- date & weekday logic ---------- */
var WD=["日","月","火","水","木","金","土"];
var now=new Date();
var dow=now.getDay();
var dateStr=now.getFullYear()+"年"+(now.getMonth()+1)+"月"+now.getDate()+"日（"+WD[dow]+"）";
$("#roadside-hdDate").textContent=dateStr;
$("#roadside-heroDate").textContent="本日 "+dateStr;

var DAY_NOTES=[
  "日曜日は棚田ウォーク朝の回と、週末朝市の日",
  "月曜日は静かな谷の日。足湯もゆったり入れます",
  "火曜日はベーカリーの新作パンが並ぶ日",
  "水曜日は生産者の直売コーナーが充実する日",
  "木曜日は直売所の加工品が入荷する日",
  "金曜日は週末の朝市に向けて畑が動き出す日",
  "土曜日は収穫体験と夕景ウォークの日"
];
$("#roadside-heroDayNote").textContent=DAY_NOTES[dow];
var updTimes=["7:38","7:42","7:35","7:47","7:41","7:44","7:39"];
var upd="今朝 "+updTimes[dow]+" 更新";
$("#roadside-freshUpd").textContent=upd;

/* open status */
var h=now.getHours()+now.getMinutes()/60;
var isThu=(dow===4);
var pill=$("#roadside-openPill");
function weekOfMonth(d){return Math.ceil(d.getDate()/7)}
var closedDay = isThu && (weekOfMonth(now)===2 || weekOfMonth(now)===4);
if(closedDay){ pill.textContent="本日は定休日です"; pill.classList.add("roadside-closed"); }
else if(h>=9 && h<18){ pill.textContent="営業中 〜18:00"; }
else if(h<9){ pill.textContent="本日 9:00 開店"; pill.classList.add("roadside-closed"); }
else { pill.textContent="本日の営業は終了しました"; pill.classList.add("roadside-closed"); }
$("#roadside-accessStatus").innerHTML="<b>本日（"+dateStr+"）の営業状況：</b>"+(closedDay?"定休日のため直売所・レストラン・ベーカリーはお休みです（トイレ・駐車場は24時間利用可）。":(h>=9&&h<18?"全施設、営業中です。直売所は18:00まで。":"直売所は9:00〜18:00の営業です。現在は営業時間外です（トイレ・駐車場は24時間利用可）。"));

/* ---------- 今朝の入荷 (weekday rotation) ---------- */
var ARRIVALS={
 0:[["白菜","1玉","¥280","佐藤 久さん","ok"],["大根","1本","¥150","佐藤 久さん","ok"],["ふじ（りんご）","4個","¥600","小林 悠太さん","low"],["里芋","1袋","¥320","清水 とめさん","ok"],["ほうれん草","1束","¥180","佐藤 久さん","ok"],["干し柿","1パック","¥540","清水 とめさん","low"]],
 1:[["白菜","1玉","¥280","佐藤 久さん","ok"],["春菊","1束","¥200","望月 ちなつさん","ok"],["大根","1本","¥150","佐藤 久さん","low"],["ふじ（りんご）","4個","¥600","小林 悠太さん","ok"],["平飼い卵","10個","¥480","高野 牧場さん","ok"],["手作り味噌","750g","¥900","加工部会","ok"]],
 2:[["フルーツトマト","1山","¥500","望月 ちなつさん","ok"],["ほうれん草","1束","¥180","佐藤 久さん","ok"],["里芋","1袋","¥320","清水 とめさん","low"],["白菜","1玉","¥280","佐藤 久さん","ok"],["シナノゴールド","4個","¥620","小林 悠太さん","ok"],["バジル","1袋","¥220","望月 ちなつさん","out"]],
 3:[["大根","1本","¥150","佐藤 久さん","ok"],["フルーツトマト","1山","¥500","望月 ちなつさん","low"],["春菊","1束","¥200","望月 ちなつさん","ok"],["ふじ（りんご）","4個","¥600","小林 悠太さん","ok"],["ほうれん草","1束","¥180","佐藤 久さん","ok"],["棚田米 2kg","1袋","¥1,350","棚田の会","low"]],
 4:[["白菜","1玉","¥280","佐藤 久さん","ok"],["里芋","1袋","¥320","清水 とめさん","ok"],["平飼い卵","10個","¥480","高野 牧場さん","low"],["大根","1本","¥150","佐藤 久さん","ok"],["巨峰ジャム","1瓶","¥680","加工部会","ok"],["ほうれん草","1束","¥180","佐藤 久さん","out"]],
 5:[["フルーツトマト","1山","¥500","望月 ちなつさん","ok"],["白菜","1玉","¥300","佐藤 久さん","ok"],["ふじ（りんご）","4個","¥600","小林 悠太さん","ok"],["大根","1本","¥150","佐藤 久さん","low"],["春菊","1束","¥200","望月 ちなつさん","ok"],["週末用 野菜セット","1箱","¥1,500","直売所セレクト","low"]],
 6:[["朝市限定 野菜セット","1箱","¥1,500","直売所セレクト","ok"],["フルーツトマト","1山","¥500","望月 ちなつさん","ok"],["白菜","1玉","¥300","佐藤 久さん","ok"],["平飼い卵","10個","¥480","高野 牧場さん","low"],["ふじ（りんご）","4個","¥600","小林 悠太さん","ok"],["里芋","1袋","¥320","清水 とめさん","ok"]]
};
var STOCK={ok:"まだあります",low:"残りわずか",out:"本日分は完売"};
function renderFresh(gridId){
  var g=document.getElementById(gridId); if(!g) return;
  g.innerHTML=ARRIVALS[dow].map(function(it){
    return '<div class="roadside-fresh-item"><span class="roadside-nm">'+it[0]+'</span><span class="roadside-stock '+(it[4]==="ok"?"":it[4])+'">'+STOCK[it[4]]+'</span><br /><span class="roadside-pr">'+it[2]+'</span> <span style="opacity:.85;font-size:.82rem">／ '+it[1]+'</span><br /><span class="roadside-who">'+it[3]+'</span></div>';
  }).join("");
}
renderFresh("roadside-freshGrid"); renderFresh("roadside-freshGrid2");
$("#roadside-freshDate").textContent=dateStr;
var fd2=$("#roadside-freshDate2"); if(fd2) fd2.textContent=dateStr;
var notes={
 0:"日曜の朝市に向けて、生産者がいつもより多めに届けてくれました。",
 1:"静かな月曜は、ゆっくり選べる日。卵と味噌も入荷しています。",
 2:"望月さんのトマトが入りました。完熟なので、お早めにどうぞ。",
 3:"週の真ん中。棚田米が少量だけ入荷しています。",
 4:"加工品の入荷日。ジャムと味噌が棚に並びました。",
 5:"週末の朝市に向けて、野菜セットを多めに用意しました。",
 6:"土曜の朝市です。収穫体験の受付も直売所前で行っています。"
};
$("#roadside-freshNote").textContent=notes[dow]+" 売り切れたら、その日はおしまいです。";
var fn2=$("#roadside-freshNote2"); if(fn2) fn2.textContent=notes[dow];
var bakeryNotes={
 0:"日曜限定「りんごデニッシュ」が焼き上がりました。9時と13時、谷の食パンも並びます。",
 1:"月曜は谷の食パンと野菜パンの日。静かな店内でゆっくりどうぞ。",
 2:"火曜は新作パンの日。今週は「春菊とチーズのパン」が初登場です。",
 3:"水曜は惣菜パンが充実。直売所の里芋を使ったコロッケパンが人気です。",
 4:"木曜は加工部会のジャムを使ったジャムパンが出ます（定休日はお休み）。",
 5:"金曜は週末用のまとめ買いが多い日。食パンはお早めに。",
 6:"土曜は朝市と合わせてパンも増量。焼きたては9時と13時です。"
};
$("#roadside-bakeryNote").textContent=bakeryNotes[dow];
$("#roadside-lunchNote").innerHTML="<b>本日（"+WD[dow]+"曜日）の日替わり定食：</b>"+(dow===1?"鶏つくねと谷野菜の味噌汁定食":dow===3?"焼き魚（鮭の味噌漬け）と小鉢の定食":dow===5?"畑の野菜カレーとサラダのセット":dow===6||dow===0?"週末限定・山菜と野菜の天丼セット":"もみじ谷定食（その日の魚と小鉢3品）")+" ¥1,280（税込）。直売所の「今朝の入荷」の野菜を使っています。";

/* ---------- news ---------- */
function fmtDate(daysAgo){
  var d=new Date(now.getTime()-daysAgo*86400000);
  return d.getFullYear()+"."+(d.getMonth()+1)+"."+d.getDate();
}
var NEWS=[
  {d:0, cat:"shop", catLabel:"直売所", text:"本日の入荷情報を更新しました。トップページの「今朝の入荷」をご覧ください"},
  {d:1, cat:"shop", catLabel:"お店", text:"ベーカリー「谷のオーブン」火曜の新作パン、今週は春菊とチーズのパンです"},
  {d:3, cat:"ev", catLabel:"イベント", text:"週末の収穫体験、今週は里芋と白菜の収穫です（要予約）"},
  {d:5, cat:"info", catLabel:"お知らせ", text:"足湯「もみじの湯」の清掃日程について（第3月曜の午前中はご利用いただけません）"},
  {d:8, cat:"ev", catLabel:"イベント", text:"月末の日曜は「谷の手作り市」。出店者の募集を開始しました"},
  {d:12, cat:"shop", catLabel:"特産品", text:"「谷の恵みギフトセット」の販売を開始しました。熨斗・メッセージカード対応"},
  {d:16, cat:"info", catLabel:"お知らせ", text:"EV急速充電器のメンテナンスが完了し、ご利用いただけるようになりました"},
  {d:21, cat:"ev", catLabel:"体験", text:"そば打ち体験の予約受付中。第1・第3土曜、各回定員8名です"}
];
function renderNews(listEl, items){
  listEl.innerHTML=items.map(function(n){
    return '<li data-cat="'+n.cat+'"><time>'+fmtDate(n.d)+'</time><span class="roadside-cat '+(n.cat==="ev"?"ev":n.cat==="info"?"info":"")+'">'+n.catLabel+'</span><a href="#" onclick="return false">'+n.text+'</a></li>';
  }).join("");
}
renderNews($("#roadside-topNews"), NEWS.slice(0,4));
renderNews($("#roadside-allNews"), NEWS);
$$(".roadside-chip").forEach(function(ch){
  ch.addEventListener("click",function(){
    $$(".roadside-chip").forEach(function(c){c.setAttribute("aria-pressed","false")});
    ch.setAttribute("aria-pressed","true");
    var f=ch.getAttribute("data-filter");
    $$("#roadside-allNews li").forEach(function(li){ li.style.display=(f==="all"||li.getAttribute("data-cat")===f)?"flex":"none"; });
  });
});

/* ---------- contact form ---------- */
var form=$("#roadside-contactForm");
form.addEventListener("submit",function(e){
  e.preventDefault();
  var name=form.elements["name"].value.trim(), email=form.elements["email"].value.trim(), body=form.elements["body"].value.trim(), type=form.elements["type"].value;
  var ok=name && body && type && /.+@.+\..+/.test(email);
  $("#roadside-formErr").style.display=ok?"none":"block";
  if(!ok) return;
  form.style.display="none";
  $("#roadside-formDone").classList.add("roadside-show");
  window.scrollTo(0,0);
});
$("#roadside-formAgain").addEventListener("click",function(){
  form.reset(); form.style.display="block"; $("#roadside-formDone").classList.remove("roadside-show");
});

/* ---------- scrub hero ---------- */
var scrubWrap=$("#roadside-scrubWrap"), plainHero=$("#roadside-plainHero");
var scrubFrames=$$(".roadside-scrub-frame",scrubWrap), scrubCaps=$$(".roadside-scrub-cap",scrubWrap), scrubDots=$$("#roadside-scrubProg i");
var scrubFinal=$("#roadside-scrubFinal"), scrubHint=$("#roadside-scrubHint");
var scrubMode=true;
$("#roadside-scrubHeroDate").textContent=$("#roadside-heroDate").textContent;
$("#roadside-scrubHeroNote").textContent=$("#roadside-heroDayNote").textContent;

$("#roadside-scrubSkip").addEventListener("click",function(){ location.hash="#/base/roadside"; });
function updateScrub(){
  if(view.hidden || !view.classList.contains("scrub-on")){ view.classList.remove("roadside-scrubbing"); return; }
  var topG=view.querySelector('.gpage[data-gpage="top"]');
  if(!topG || topG.hidden){ view.classList.remove("roadside-scrubbing"); return; }
  var rect=scrubWrap.getBoundingClientRect();
  var total=scrubWrap.offsetHeight-window.innerHeight;
  var scrolled=Math.min(Math.max(-rect.top,0), Math.max(total,1));
  var p= total>0 ? scrolled/total : 0;
  var n=scrubFrames.length;
  var fp=p*(n-1);
  scrubFrames.forEach(function(f,i){ f.style.opacity=String(Math.max(0,1-Math.abs(fp-i))); });
  var idx=Math.min(n-1, Math.round(fp));
  scrubCaps.forEach(function(c,i){ c.classList.toggle("roadside-on", i===idx && p<0.965); });
  scrubDots.forEach(function(d,i){ d.classList.toggle("roadside-on", i<=idx); });
  var fo=Math.min(1, Math.max(0,(p-0.90)/0.08));
  scrubFinal.style.opacity=String(fo);
  scrubFinal.style.pointerEvents=fo>0.6?"auto":"none";
  scrubHint.style.opacity= p<0.04 ? "1":"0";
  view.classList.toggle("roadside-scrubbing", rect.top<=0 && rect.bottom>window.innerHeight*0.55);
}
window.addEventListener("scroll",updateScrub,{passive:true});
window.addEventListener("resize",updateScrub);

/* ---------- init ---------- */
buildNav();
function syncNav(){
  var seg=(location.hash.split("/")[3]||"top").replace(/[^a-z]/g,"");
  if(!seg) seg="top";
  $$("[data-nav]").forEach(function(b){ if(b.getAttribute("data-nav")===seg) b.setAttribute("aria-current","page"); else b.removeAttribute("aria-current"); });
}
window.addEventListener("hashchange", syncNav);
syncNav();
})();

        // ---------- roadside: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-roadsideto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-roadsideto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 5 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-yaoya");
          if (!view) return;

(function(){
// ---- 日付を自動表示（曜日つき） ----
var now = new Date();
var wdays = ['日','月','火','水','木','金','土'];
var label = now.getFullYear() + '年' + (now.getMonth()+1) + '月' + now.getDate() + '日（' + wdays[now.getDay()] + '）';
document.getElementById('yaoya-todayLabel').textContent = label;
var dtEl = document.querySelector('[data-today]');
if (dtEl) dtEl.textContent = label;
document.getElementById('yaoya-morningWhen').textContent = '— ' + (now.getMonth()+1) + '/' + now.getDate() + '（' + wdays[now.getDay()] + '）朝6:30 更新';

// ---- ティッカー ----
var tickItems = ['本日の特売：完熟トマト ¥298','春キャベツ 1玉 ¥178','とちあいか 1パック ¥498','葉付き大根 1本 ¥150','配達は¥2,000以上で無料','贈答用果物の箱詰め承ります','いらっしゃい！今日も旬が揃ってます'];
var tickHtml = tickItems.map(function(t){ return '<span>● ' + t + '</span>';}).join('');
document.getElementById('yaoya-ticker').innerHTML = tickHtml + tickHtml;

// ---- 今朝の仕入れ：日替わりローテーション ----
var pool = [
{n:'完熟トマト', o:'静岡県産', d:'樹上完熟。今日は大玉が揃いました', p:'¥298 / 4個'},
{n:'春キャベツ', o:'千葉県産', d:'ふんわり巻き。生食向き', p:'¥178 / 1玉'},
{n:'葉付き大根', o:'練馬区産', d:'朝掘り。葉までおいしい', p:'¥150 / 1本'},
{n:'ほうれん草', o:'埼玉県産', d:'根元の赤い甘いやつ', p:'¥198 / 1束'},
{n:'いちご とちあいか', o:'栃木県産', d:'今季もの。香りが強い', p:'¥498 / 1パック'},
{n:'温州みかん', o:'愛媛県産', d:'小玉で甘い。当たりのロット', p:'¥580 / 約1kg'},
{n:'なす', o:'高知県産', d:'艶々。揚げ浸し日和', p:'¥248 / 4本'},
{n:'ブロッコリー', o:'愛知県産', d:'つぼみが締まった濃緑', p:'¥218 / 1株'},
{n:'サンふじ', o:'青森県産', d:'蜜入りチェック済み', p:'¥198 / 1個'},
{n:'じゃがいも 男爵', o:'北海道産', d:'ホクホク。コロッケに', p:'¥298 / 約1kg'},
{n:'パプリカ 3色', o:'茨城県産ほか', d:'彩りセット。肉厚です', p:'¥358 / 3個'},
{n:'バナナ', o:'フィリピン産', d:'食べごろまであと2日が狙い目', p:'¥158 / 1房'}
];
var start = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000) % pool.length;
var picks = [];
for (var i = 0; i < 6; i++) picks.push(pool[(start + i) % pool.length]);
document.getElementById('yaoya-morningList').innerHTML = picks.map(function(x){
return '<li>' + x.n + '（' + x.o + '）<small>' + x.d + '</small><span class="yaoya-p">' + x.p + '</span></li>';
}).join('');

// ---- お問い合わせ：メールアプリで送信 ----
document.getElementById('yaoya-contactForm').addEventListener('submit', function(e){
e.preventDefault();
var f = e.target;
var subject = '【まる八へのお問い合わせ】' + f.type.value + '｜' + f.name.value + ' さま';
var body = 'お名前：' + f.name.value + '\nメール：' + f.email.value + '\n種類：' + f.type.value + '\n\n' + f.body.value;
window.location.href = 'mailto:info@maruhachi-yaoya.example.jp?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
document.getElementById('yaoya-sentMsg').classList.add('yaoya-show');
});

// ---- ヒーロー：スクラブ付き／無しの切り替え ----
var scrubHero = document.getElementById('yaoya-scrubHero');
var plainHero = document.getElementById('yaoya-plainHero');
var frames = Array.prototype.slice.call(scrubHero.querySelectorAll('[data-frame]'));
var scrubFinal = document.getElementById('yaoya-scrubFinal');
var scrubHint = document.getElementById('yaoya-scrubHint');
var progressBox = document.getElementById('yaoya-scrubProgress');
var dots = frames.map(function(){
  var i = document.createElement('i');
  progressBox.appendChild(i);
  return i;
});
var scrubMode = true;



function clamp01(x){ return x < 0 ? 0 : (x > 1 ? 1 : x); }

function updateScrub(){
  if (view.hidden || !view.classList.contains("scrub-on")) return;
  var rect = scrubHero.getBoundingClientRect();
  var total = scrubHero.offsetHeight - window.innerHeight;
  var p = total > 0 ? clamp01(-rect.top / total) : 0;

  // スクラブ中（ステージが画面を覆っている間）はヘッダーを隠す
  var inScrub = rect.top <= 0 && rect.bottom > window.innerHeight;
  view.classList.toggle('yaoya-scrubbing', inScrub);

  var n = frames.length;
  var pos = p * (n - 1 + 0.55); // 末尾に最終フレームの静止区間を持たせる
  frames.forEach(function(fr, i){
    var d = pos - i;
    var op, sc = 1, capOp = 0, capY = 18;
    if (i === n - 1){
      op = clamp01(d + 1);
    } else if (d <= -1){
      op = 0;
    } else if (d < 0){
      op = d + 1; sc = 1 + (1 - op) * 0.04;
    } else if (d < 1){
      op = 1 - d * 0.92; sc = 1 + d * 0.05;
    } else {
      op = 0;
    }
    if (i < n - 1){
      var cd = Math.abs(pos - i);
      capOp = clamp01(1 - cd * 2.4);
      capY = 18 * (1 - capOp);
    }
    fr.style.opacity = op.toFixed(3);
    fr.style.transform = 'scale(' + sc.toFixed(4) + ')';
    fr.style.zIndex = i + 1;
    var cap = fr.querySelector('.yaoya-scrub-cap');
    if (cap){
      cap.style.opacity = capOp.toFixed(3);
      cap.style.transform = 'translateY(' + capY.toFixed(1) + 'px)';
    }
    dots[i].classList.toggle('yaoya-on', Math.round(Math.min(pos, n - 1)) === i);
  });
  var fin = clamp01((p - 0.86) / 0.1);
  scrubFinal.style.display = fin > 0 ? 'flex' : 'none';
  scrubFinal.style.opacity = fin.toFixed(3);
  scrubFinal.style.pointerEvents = p > 0.9 ? 'auto' : 'none';
  scrubHint.style.opacity = p > 0.04 ? '0' : '1';
}

var ticking = false;
function onScroll(){
  if (ticking) return;
  ticking = true;
  requestAnimationFrame(function(){ updateScrub(); ticking = false; });
}
window.addEventListener('scroll', onScroll, { passive:true });
window.addEventListener('resize', onScroll);

})();

        // ---------- yaoya: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-yaoyato]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-yaoyato"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 6 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-bicycle");
          if (!view) return;

(function(){
var btns=document.querySelectorAll('.bicycle-filters button');
var cards=document.querySelectorAll('.bicycle-bike');
btns.forEach(function(b){ b.addEventListener('click',function(){
btns.forEach(function(x){x.classList.remove('bicycle-active')}); b.classList.add('bicycle-active');
var f=b.getAttribute('data-f');
cards.forEach(function(c){ c.style.display=(f==='all'||c.getAttribute('data-cat')===f)?'':'none';});
});});
var form=document.getElementById('bicycle-contactForm');
form.addEventListener('submit',function(e){
e.preventDefault();
var fd=new FormData(form);
var subject=encodeURIComponent(''+fd.get('type'));
var body=encodeURIComponent('お名前：'+fd.get('name')+'\nメール：'+fd.get('email')+'\n\n'+fd.get('msg'));
window.location.href='mailto:info@pedal-kobo-setagaya.example.jp?subject='+subject+'&body='+body;
document.getElementById('bicycle-formDone').style.display='block';
});
/* ---- scrub hero ---- */
var scrub=document.getElementById('bicycle-scrubHero');
var plain=document.getElementById('bicycle-plainHero');
var scenes=scrub.querySelectorAll('.bicycle-scrub-scene');
var caps=scrub.querySelectorAll('.bicycle-scrub-cap');
var dots=document.querySelectorAll('#bicycle-scrubDots i');
var finalEl=document.getElementById('bicycle-scrubFinal');
var hint=document.getElementById('bicycle-scrubHint');
var N=scenes.length;
var scrubMode=true;
var reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function renderScrub(){
if(view.hidden||!view.classList.contains("scrub-on")){view.classList.remove('bicycle-scrubbing');return;}
var rect=scrub.getBoundingClientRect();
var total=scrub.offsetHeight-window.innerHeight;
var p=total>0?clamp(-rect.top/total,0,1):0;
var pos=p*(N-1+0.55);
var active=Math.min(N-1,Math.floor(pos));
scenes.forEach(function(s,i){
var d=Math.abs(pos-i);
var o=clamp(1.25-d,0,1);
if(i===N-1&&pos>=N-1)o=1;
s.style.opacity=o;
var sc=reduced?1:1.14-0.14*clamp(1-d,0,1);
s.style.transform='scale('+sc+')';
s.style.zIndex=i===active?2:1;
});
caps.forEach(function(c,i){
var d=Math.abs(pos-i);
var o=(i===N-1)?0:clamp(1.0-Math.abs(pos-(i+0.05)),0,1);
c.style.opacity=o;
c.style.transform='translateY('+(16*(1-o))+'px)';
});
var fo=clamp((pos-(N-1.15))/0.45,0,1);
finalEl.style.opacity=fo;
finalEl.classList.toggle('bicycle-on',fo>0.6);
finalEl.inert=fo<=0.6;
hint.style.opacity=p>0.02?0:0.9;
dots.forEach(function(dt,i){dt.classList.toggle('bicycle-on',i===active);});
var inScrub=rect.top<=1&&rect.bottom>window.innerHeight+1&&p<0.995;
view.classList.toggle('bicycle-scrubbing',inScrub);
}
var ticking=false;
function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(function(){renderScrub();ticking=false;});}}
window.addEventListener('scroll',onScroll,{passive:true});
window.addEventListener('resize',onScroll);

renderScrub();
})();

        // ---------- bicycle: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-bicycleto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-bicycleto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 7 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-tuning");
          if (!view) return;


(function(){
// ticker duplicate for seamless loop
var t=document.getElementById('tuning-ticker'); t.innerHTML+=t.innerHTML;

// mobile nav
var b=document.getElementById('tuning-burger'), m=document.getElementById('tuning-mnav');
b.addEventListener('click',function(){var o=m.classList.toggle('tuning-open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰';});
m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){m.classList.remove('tuning-open');b.textContent='☰';});});

// count up
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function count(el){
var to=+el.dataset.to;
if(reduce){el.textContent=to.toLocaleString();return;}
var st=null;
function step(ts){ if(!st)st=ts; var p=Math.min((ts-st)/1400,1); var e=1-Math.pow(1-p,3); el.textContent=Math.round(to*e).toLocaleString(); if(p<1)requestAnimationFrame(step);}
requestAnimationFrame(step);
}
var io=new IntersectionObserver(function(es){es.forEach(function(e){ if(e.isIntersecting){ if(e.target.classList.contains('tuning-count'))count(e.target); e.target.classList.add('tuning-in'); io.unobserve(e.target);}});},{threshold:.25});
document.querySelectorAll('.tuning-count:not(.tuning-hero-count),.tuning-reveal').forEach(function(el){io.observe(el);});

// scrub hero
var scrubOn=true;
var scrub=document.getElementById('tuning-top'), frames=document.querySelectorAll('[data-frame]'), caps=document.querySelectorAll('[data-cap]'),
heroFinal=document.getElementById('tuning-heroFinal'), barFill=document.getElementById('tuning-scrubBarFill'),
numEl=document.getElementById('tuning-scrubNum'), hint=document.getElementById('tuning-scrubHint'),
F=frames.length, counted=false, ticking=false;
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function renderScrub(){
ticking=false;
if(!scrubOn||view.hidden)return;
if(!view.classList.contains("scrub-on")){if(!counted){counted=true;document.querySelectorAll(".tuning-hero-count").forEach(count);}return;}
var total=scrub.offsetHeight-window.innerHeight;
var rect=scrub.getBoundingClientRect();
var p=total>0?clamp(-rect.top/total,0,1):1;
var pos=p*F;
for(var i=0;i<F;i++){
var fr=frames[i], img=fr.querySelector('img');
var fi=i===0?1:clamp((pos-(i-0.35))/0.35,0,1);
var op=(i===F-1||pos<i+1)?fi:0;
fr.style.opacity=op;
var lp=clamp((pos-(i-0.35))/1.35,0,1);
img.style.transform='scale('+(1.14-0.12*lp)+') translateY('+(10-20*lp)+'px)';
}
for(var c=0;c<caps.length;c++){
var cin=c===0?1:clamp((pos-c-0.02)/0.22,0,1);
var co=cin*clamp((c+0.85-pos)/0.18,0,1);
caps[c].style.opacity=co;
caps[c].style.transform='translateX(-50%) translateY('+((1-cin)*26-clamp((pos-(c+0.6))/0.25,0,1)*14)+'px)';
}
var ho=clamp((pos-(F-1)-0.15)/0.45,0,1);
heroFinal.style.opacity=ho;
heroFinal.style.transform='translateY('+((1-ho)*30)+'px)';
heroFinal.style.pointerEvents=ho>0.6?'auto':'none';
if(barFill)barFill.style.width=(p*100)+'%';
if(numEl)numEl.textContent=('0'+Math.min(F,Math.floor(pos)+1)).slice(-2);
if(hint)hint.style.opacity=pos<0.45?1:0;
view.classList.toggle('tuning-scrub-done',p>=0.985);
if(pos>F-0.7&&!counted){counted=true;document.querySelectorAll('.tuning-hero-count').forEach(count);}
}
function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(renderScrub);}}
if(scrubOn){window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',onScroll);renderScrub();}
else{document.querySelectorAll('.tuning-hero-count').forEach(count);}

// parts filter
var btns=document.querySelectorAll('.tuning-filters button'), parts=document.querySelectorAll('.tuning-part');
btns.forEach(function(btn){btn.addEventListener('click',function(){
btns.forEach(function(x){x.classList.remove('tuning-on')}); btn.classList.add('tuning-on');
var f=btn.dataset.f;
parts.forEach(function(p){ p.style.display=(f==='all'||p.dataset.cat===f)?'':'none';});
});});

// form (demo: in-page confirmation + mailto draft)
var form=document.getElementById('tuning-cform'), done=document.getElementById('tuning-done');
form.addEventListener('submit',function(ev){
ev.preventDefault();
var name=document.getElementById('tuning-name').value.trim(),
email=document.getElementById('tuning-email').value.trim(),
msg=document.getElementById('tuning-msg').value.trim();
if(!name||!email||!msg){ done.className='done show'; done.innerHTML='⚠ <b>未入力の必須項目があります。</b> お名前・メールアドレス・内容をご確認ください。'; done.scrollIntoView({behavior:'smooth',block:'center'}); return;}
if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)){ done.className='done show'; done.innerHTML='⚠ <b>メールアドレスの形式をご確認ください。</b>'; return;}
var type=document.getElementById('tuning-type').value, car=document.getElementById('tuning-car').value.trim();
var body=encodeURIComponent('お名前: '+name+'\n車種: '+(car||'—')+'\n種別: '+type+'\n\n'+msg);
done.className='done show';
done.innerHTML='<b>入力内容を受け付けました（デモ表示）。</b><br>'+name+' 様 — 「'+type+'」として下書きを作成しました。実際に送信する場合は <a href="mailto:info@garage-apex.example.jp?subject='+encodeURIComponent(''+type)+'&body='+body+'" style="color:#4ade80;font-weight:700">こちらからメールアプリで送信</a> してください。';
done.scrollIntoView({behavior:'smooth',block:'center'});
});
})();

        // ---------- tuning: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-tuningto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-tuningto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 8 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-bankin");
          if (!view) return;

(function(){
  /* ticker */
  var words = ["鈑金 BANKIN","塗装 PAINT","フレーム修正 FRAME","調色 COLOR MATCH","磨き POLISH","全塗装 ALL PAINT","旧車 RESTORE","保険修理 INSURANCE"];
  var html = words.map(function(w){return "<span>"+w.replace(" "," <b>—</b> ")+"</span>"}).join("");
  document.getElementById("bankin-ticker").innerHTML = html + html;

  /* count-up */
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fmt = function(n){ return n.toLocaleString("ja-JP"); };
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(!e.isIntersecting) return;
      var el = e.target, target = parseInt(el.getAttribute("data-count"),10);
      io.unobserve(el);
      if(reduced){ el.textContent = fmt(target); return; }
      var t0 = null, dur = 1400;
      function tick(t){
        if(!t0) t0 = t;
        var p = Math.min((t - t0)/dur, 1);
        var v = Math.floor(target * (1 - Math.pow(1-p, 3)));
        el.textContent = fmt(v);
        if(p < 1) requestAnimationFrame(tick); else el.textContent = fmt(target);
      }
      requestAnimationFrame(tick);
    });
  }, {threshold:.5});
  document.querySelectorAll("[data-count]").forEach(function(el){ io.observe(el); });

  /* before / after slider */
  var ba = document.getElementById("bankin-ba");
  function setPos(clientX){
    var r = ba.getBoundingClientRect();
    var p = ((clientX - r.left) / r.width) * 100;
    p = Math.max(2, Math.min(98, p));
    ba.style.setProperty("--pos", p + "%");
  }
  var dragging = false;
  ba.addEventListener("pointerdown", function(e){ dragging = true; ba.setPointerCapture(e.pointerId); setPos(e.clientX); });
  ba.addEventListener("pointermove", function(e){ if(dragging) setPos(e.clientX); });
  ba.addEventListener("pointerup", function(){ dragging = false; });
  ba.addEventListener("pointercancel", function(){ dragging = false; });

  /* photo thumbnails (in-memory preview only) */
  var input = document.getElementById("bankin-f-photos");
  var thumbs = document.getElementById("bankin-thumbs");
  input.addEventListener("change", function(){
    thumbs.innerHTML = "";
    Array.prototype.slice.call(input.files, 0, 4).forEach(function(f){
      var url = URL.createObjectURL(f);
      var img = document.createElement("img");
      img.src = url; img.alt = "添付写真のプレビュー";
      thumbs.appendChild(img);
    });
  });

  /* form: in-page confirmation (demo) */
  var form = document.getElementById("bankin-estimate-form");
  form.addEventListener("submit", function(e){
    e.preventDefault();
    var name = document.getElementById("bankin-f-name");
    var mail = document.getElementById("bankin-f-mail");
    var part = document.getElementById("bankin-f-part");
    var bad = null;
    [name, mail, part].forEach(function(el){ el.style.borderColor = ""; });
    if(!name.value.trim()) bad = name;
    else if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail.value.trim())) bad = mail;
    else if(!part.value) bad = part;
    if(bad){ bad.style.borderColor = "#ff5a1f"; bad.focus(); return; }
    var done = document.getElementById("bankin-done");
    done.style.display = "block";
    done.scrollIntoView({behavior: reduced ? "auto" : "smooth", block:"center"});
  });

  /* scrub hero */
  var scrubWrap = document.getElementById("bankin-scrubWrap");
  var scrubSticky = document.getElementById("bankin-scrubSticky");
  var plainHero = document.getElementById("bankin-plainHero");
  var scrubFrames = Array.prototype.slice.call(scrubWrap.querySelectorAll(".bankin-scrub-frame"));
  var scrubCaps = Array.prototype.slice.call(scrubWrap.querySelectorAll(".bankin-scrub-cap"));
  var scrubDots = Array.prototype.slice.call(document.querySelectorAll("#bankin-scrubProg i"));
  var scrubFinal = document.getElementById("bankin-scrubFinal");
  var scrubHint = document.getElementById("bankin-scrubHint");
  var scrubMode = true;
  
      document.getElementById("bankin-scrubSkip").addEventListener("click", function(){ location.hash = "#/base/bankin"; });
  function updateScrub(){
    if(view.hidden || !view.classList.contains("scrub-on")){ view.classList.remove("bankin-scrubbing"); return; }
    var rect = scrubWrap.getBoundingClientRect();
    var total = scrubWrap.offsetHeight - scrubSticky.offsetHeight;
    var scrolled = Math.min(Math.max(-rect.top, 0), Math.max(total, 1));
    var p = total > 0 ? scrolled / total : 0;
    var n = scrubFrames.length;
    var fp = p * (n - 1);
    scrubFrames.forEach(function(f, i){
      var o = i === 0 ? 1 : Math.min(1, Math.max(0, (fp - (i - 1) - 0.15) / 0.7));
      f.style.opacity = String(o);
    });
    var idx = Math.min(n - 1, Math.round(fp));
    scrubCaps.forEach(function(c, i){ c.classList.toggle("bankin-on", i === idx && p < 0.965); });
    scrubDots.forEach(function(d, i){ d.classList.toggle("bankin-on", i <= idx); });
    var fo = Math.min(1, Math.max(0, (p - 0.90) / 0.08));
    scrubFinal.style.opacity = String(fo);
    scrubFinal.style.pointerEvents = fo > 0.6 ? "auto" : "none";
    scrubFinal.classList.toggle("bankin-ready", fo > 0.6);
    scrubHint.style.opacity = p < 0.04 ? "1" : "0";
    view.classList.toggle("bankin-scrubbing", rect.top <= 0 && rect.bottom > scrubSticky.offsetHeight * 0.55);
  }
  window.addEventListener("scroll", updateScrub, {passive:true});
  window.addEventListener("resize", updateScrub);
  /* iPhoneのWebViewではスクロールイベントが間引かれることがあるため、
     rAFでもスクロール位置の変化を監視してスクラブを追従させる */
  var lastScrollY = -1;
  (function watchScroll(){
    var y = window.scrollY || window.pageYOffset || 0;
    if(y !== lastScrollY){ lastScrollY = y; updateScrub(); }
    requestAnimationFrame(watchScroll);
  })();
  updateScrub();
})();

        // ---------- bankin: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-bankinto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-bankinto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 9 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-usedcar");
          if (!view) return;

var CARS=[
{id:"DG-1042",name:"スズキ ハスラー",grade:"ハイブリッドX 全方位モニター付",cat:"kei",img:"/base/assets/f22f2b1d940d3bef.jpg",price:128,total:139,year:"2022年（R4）",mile:"1.8万km",shaken:"車検2年付",color:"アクティブイエロー×ホワイト",mission:"CVT",fuel:"ハイブリッド",repair:"修復歴なし",isNew:true,points:"今朝入荷したばかりの一台。メーカー保証の残りあり。全方位モニターと衝突被害軽減ブレーキ付きで、初めての車にもおすすめです。禁煙車・ワンオーナー。"},
{id:"DG-1039",name:"ホンダ フィット",grade:"e:HEV BASIC",cat:"compact",img:"/base/assets/161b0ac835922cef.jpg",price:118,total:129,year:"2021年（R3）",mile:"3.2万km",shaken:"2027年6月",color:"プラチナホワイト",mission:"CVT",fuel:"ハイブリッド",repair:"修復歴なし",isNew:true,points:"燃費の良さが自慢のe:HEV。通勤片道30分の方に人気の条件です。タイヤは2025年に4本交換済み、バッテリー状態も良好です。"},
{id:"DG-1041",name:"日産 エルグランド",grade:"250 ハイウェイスター S",cat:"minivan",img:"/base/assets/d6732d783df92243.jpg",price:398,total:415,year:"2021年（R3）",mile:"4.1万km",shaken:"2027年3月",color:"ファントムブラック",mission:"CVT",fuel:"ガソリン",repair:"修復歴なし",isNew:true,points:"両側パワースライドドア、後席モニター付き。7人乗りで家族旅行にも送迎にも。内装クリーニング済み、シートの状態が非常に良い一台です。"},
{id:"DG-1036",name:"ボルボ XC90",grade:"B5 AWD モメンタム",cat:"suv",img:"/base/assets/dad6973622057443.jpg",price:458,total:476,year:"2020年（R2）",mile:"5.6万km",shaken:"2026年11月",color:"ブライトシルバー",mission:"8AT",fuel:"マイルドハイブリッド",repair:"修復歴なし",isNew:true,points:"安全装備が充実した7人乗りSUV。正規ディーラー整備記録簿が揃っています。四駆で冬の榛名・軽井沢方面のドライブも安心です。"},
{id:"DG-1028",name:"プジョー 3008",grade:"GT Line",cat:"suv",img:"/base/assets/d912811bb6e8898c.jpg",price:238,total:254,year:"2020年（R2）",mile:"4.8万km",shaken:"2027年1月",color:"メタリックシルバー",mission:"8AT",fuel:"ガソリン",repair:"修復歴なし",points:"輸入車らしいデザインと乗り味が楽しめる一台。当店は輸入車の整備実績も豊富で、納車後の車検・整備まで面倒を見ます。"},
{id:"DG-1033",name:"トヨタ 86",grade:"GT リミテッド",cat:"sports",img:"/base/assets/f689161d56d46de6.jpg",price:148,total:162,year:"2013年（H25）",mile:"3.9万km",shaken:"車検2年付",color:"ライトニングレッド",mission:"6MT",fuel:"ガソリン",repair:"修復歴なし",points:"6速マニュアルのFRスポーツクーペ。クラッチ・タイヤ交換済み。趣味の一台を探している方へ。ガレージ保管でボディの艶が残っています。"},
{id:"DG-1030",name:"マツダ アテンザセダン",grade:"XD Lパッケージ",cat:"sedan",img:"/base/assets/ce3ee70348ea44aa.jpg",price:178,total:192,year:"2019年（H31）",mile:"6.3万km",shaken:"2026年12月",color:"スノーフレイクホワイト",mission:"6AT",fuel:"ディーゼル",repair:"修復歴なし",points:"長距離で真価を発揮するクリーンディーゼル。本革シート、BOSEサウンド付き。出張の多いビジネスパーソンに選ばれています。"},
{id:"DG-1025",name:"ダイハツ ムーヴ",grade:"カスタム X",cat:"kei",img:"/base/assets/2389ab1d96c51b59.jpg",price:89,total:99,year:"2020年（R2）",mile:"5.1万km",shaken:"2027年5月",color:"ブラックマイカ",mission:"CVT",fuel:"ガソリン",repair:"修復歴なし",points:"取り回しの良いサイズで、買い物と送迎の日常使いに最適。スマートアシスト付き。総額100万円以下で収まる、家計にやさしい一台です。"},
{id:"DG-1019",name:"スズキ ハスラー（売約済）",grade:"ハイブリッドG",cat:"kei",img:"/base/assets/f22f2b1d940d3bef.jpg",price:109,total:119,year:"2021年（R3）",mile:"2.7万km",shaken:"2027年2月",color:"イエロー×ホワイト",mission:"CVT",fuel:"ハイブリッド",repair:"修復歴なし",sold:true,points:"昨日ご成約いただきました。ありがとうございました。同型車の入荷予定は来週です。ご希望の方はフォームからお知らせください。"}
];
function yen(n){return n.toLocaleString("ja-JP");}
function cardHTML(c){
var badge=c.sold?'<span class="usedcar-badge usedcar-sold">売約済</span>':(c.isNew?'<span class="usedcar-badge usedcar-fresh">本日入荷</span>':'<span class="usedcar-badge">在庫あり</span>');
return '<article class="usedcar-car"><figure><img src="'+c.img+'" alt="'+c.name+' の写真" loading="lazy">'+badge+'</figure><div class="usedcar-car-body"><h3>'+c.name+'</h3><div class="usedcar-grade">'+c.grade+' ／ 在庫番号 '+c.id+'</div><div class="usedcar-price">¥'+yen(c.price)+'万 <small>車両価格</small><br><span class="usedcar-total">支払総額 ¥'+yen(c.total)+'万円（税込）</span></div><dl class="usedcar-spec"><div><dt>年式 </dt><dd>'+c.year+'</dd></div><div><dt>走行 </dt><dd>'+c.mile+'</dd></div><div><dt>車検 </dt><dd>'+c.shaken+'</dd></div><div><dt>修復歴 </dt><dd>'+c.repair+'</dd></div></dl><div class="usedcar-actions"><button class="usedcar-btn usedcar-dark" data-detail="'+c.id+'">詳細を見る</button></div></div></article>';
}
function renderToday(){document.getElementById("usedcar-todayGrid").innerHTML=CARS.filter(function(c){return c.isNew;}).map(cardHTML).join("");}
function renderStock(f){
var list=f==="all"?CARS:CARS.filter(function(c){return c.cat===f;});
document.getElementById("usedcar-stockGrid").innerHTML=list.map(cardHTML).join("");
document.getElementById("usedcar-stockCount").textContent="現在 "+list.length+" 台を表示中（展示場の在庫は全86台 — 掲載は人気車を中心に毎日入れ替えています）";
bindDetail();
}
function monthly(priceWan,downWan,months){
var principal=(priceWan-downWan)*10000; if(principal<0)principal=0;
var r=0.039/12; if(principal===0)return 0;
var m=principal*r*Math.pow(1+r,months)/(Math.pow(1+r,months)-1);
return Math.round(m);
}
function showDetail(id){
var c=null; CARS.forEach(function(x){if(x.id===id)c=x;}); if(!c)return;
var m=monthly(c.total,20,60);
document.getElementById("usedcar-detailBox").innerHTML='<figure><img src="'+c.img+'" alt="'+c.name+' の写真"></figure><div class="usedcar-detail-body"><span class="usedcar-badge" style="position:static">'+(c.sold?'売約済':'在庫番号 '+c.id)+'</span><h3>'+c.name+' '+c.grade+'</h3><div class="usedcar-price">支払総額 ¥'+yen(c.total)+'万円 <small>（車両価格 ¥'+yen(c.price)+'万円・税込）</small></div><table class="usedcar-spec-table"><tr><th>年式</th><td>'+c.year+'</td></tr><tr><th>走行距離</th><td>'+c.mile+'</td></tr><tr><th>車検</th><td>'+c.shaken+'</td></tr><tr><th>ボディカラー</th><td>'+c.color+'</td></tr><tr><th>ミッション</th><td>'+c.mission+'</td></tr><tr><th>燃料</th><td>'+c.fuel+'</td></tr><tr><th>修復歴</th><td>'+c.repair+'（第三者機関の車両状態評価書付き）</td></tr></table><div class="usedcar-points"><b>スタッフからのひとこと：</b>'+c.points+'</div><p style="font-size:14px;margin:14px 0 6px">ローン例：頭金20万円・60回払いの場合 <b>月々 約¥'+yen(m)+'</b>（実質年率3.9%の目安）</p><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><a class="usedcar-btn" href="#contact">この車について相談する</a><a class="usedcar-btn usedcar-light" href="#loan">ローンを計算する</a></div></div>';
document.getElementById("usedcar-detail").scrollIntoView({behavior:"smooth"});
}
function bindDetail(){document.querySelectorAll("[data-detail]").forEach(function(b){b.addEventListener("click",function(){showDetail(b.getAttribute("data-detail"));});});}
renderToday(); renderStock("all");
showDetailSilent("DG-1042");
function showDetailSilent(id){var c=CARS[0];var m=monthly(c.total,20,60);document.getElementById("usedcar-detailBox").innerHTML='<figure><img src="'+c.img+'" alt="'+c.name+' の写真"></figure><div class="usedcar-detail-body"><span class="usedcar-badge usedcar-fresh" style="position:static">本日入荷</span><h3>'+c.name+' '+c.grade+'</h3><div class="usedcar-price">支払総額 ¥'+yen(c.total)+'万円 <small>（車両価格 ¥'+yen(c.price)+'万円・税込）</small></div><table class="usedcar-spec-table"><tr><th>年式</th><td>'+c.year+'</td></tr><tr><th>走行距離</th><td>'+c.mile+'</td></tr><tr><th>車検</th><td>'+c.shaken+'</td></tr><tr><th>ボディカラー</th><td>'+c.color+'</td></tr><tr><th>ミッション</th><td>'+c.mission+'</td></tr><tr><th>燃料</th><td>'+c.fuel+'</td></tr><tr><th>修復歴</th><td>'+c.repair+'（第三者機関の車両状態評価書付き）</td></tr></table><div class="usedcar-points"><b>スタッフからのひとこと：</b>'+c.points+'</div><p style="font-size:14px;margin:14px 0 6px">ローン例：頭金20万円・60回払いの場合 <b>月々 約¥'+yen(m)+'</b>（実質年率3.9%の目安）</p><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><a class="usedcar-btn" href="#contact">この車について相談する</a><a class="usedcar-btn usedcar-light" href="#loan">ローンを計算する</a></div></div>';}
document.getElementById("usedcar-filters").addEventListener("click",function(e){var b=e.target.closest(".usedcar-chip");if(!b)return;document.querySelectorAll(".usedcar-chip").forEach(function(x){x.setAttribute("aria-pressed","false");});b.setAttribute("aria-pressed","true");renderStock(b.getAttribute("data-f"));});
bindDetail();
/* ticker */
var ticks=["ハスラー ハイブリッドX 入荷しました（走行1.8万km）","フィット e:HEV BASIC 入荷しました（2021年式）","エルグランド 250 ハイウェイスターS 入荷しました","XC90 B5 AWD 入荷しました（ディーラー記録簿あり）","昨日は3台ご成約 — ハスラーG、ノート、タント"];var ti=0;
setInterval(function(){ti=(ti+1)%ticks.length;document.getElementById("usedcar-tickerText").textContent=ticks[ti];},4000);
/* sticky cta: show after scrolling past the hero */
var scta=document.getElementById("usedcar-stickyCta");
function onScroll(){if(window.scrollY>420){scta.classList.add("usedcar-show");}else{scta.classList.remove("usedcar-show");}}
window.addEventListener("scroll",onScroll,{passive:true});onScroll();
/* loan calc */
function calc(){var p=+document.getElementById("usedcar-calcPrice").value||0;var d=+document.getElementById("usedcar-calcDown").value||0;var n=+document.getElementById("usedcar-calcMonths").value;var m=monthly(p,d,n);document.getElementById("usedcar-calcOut").textContent="¥"+yen(m);document.getElementById("usedcar-calcNote").textContent="借入額 "+Math.max(p-d,0)+"万円 ／ "+n+"回払い ／ ボーナス払いなしの場合";}
["usedcar-calcPrice","usedcar-calcDown","usedcar-calcMonths"].forEach(function(id){document.getElementById(id).addEventListener("input",calc);document.getElementById(id).addEventListener("change",calc);});calc();
/* form -> mailto */
document.getElementById("usedcar-consultForm").addEventListener("submit",function(e){e.preventDefault();var t=document.getElementById("usedcar-fType").value;var n=document.getElementById("usedcar-fName").value;var m=document.getElementById("usedcar-fMail").value;var b=document.getElementById("usedcar-fBody").value;var box=document.getElementById("usedcar-confirmBox");var subject=encodeURIComponent(""+t+" - "+n+"様");var body=encodeURIComponent("お問い合わせの種類："+t+"\nお名前："+n+"\nメールアドレス："+m+"\n\n"+b);box.innerHTML="<b>入力内容を確認しました。</b><br>種類："+t+"<br>お名前："+n+"<br>メール："+m+"<br><br><a class='usedcar-btn' href='mailto:info@drive-kobo.example.jp?subject="+subject+"&body="+body+"'>メールアプリで送信する</a><p class='usedcar-form-note'>※ デモサイトのため、宛先はサンプルアドレスになっています。</p>";box.classList.add("usedcar-show");box.scrollIntoView({behavior:"smooth",block:"center"});});
/* hero scrub / plain toggle */
var heroMode="scrub";
var scrubWrap=document.getElementById("usedcar-scrubWrap");
var plainHero=document.getElementById("usedcar-plainHero");
var topbarEl=document.querySelector(".usedcar-topbar");
var scrubFrames=Array.prototype.slice.call(document.querySelectorAll(".usedcar-scrub-frame"));
var scrubCaps=Array.prototype.slice.call(document.querySelectorAll(".usedcar-scrub-cap"));
var scrubFinal=document.getElementById("usedcar-scrubFinal");
var scrubFinalShade=document.getElementById("usedcar-scrubFinalShade");
var scrubDots=Array.prototype.slice.call(document.querySelectorAll("#usedcar-scrubDots i"));
var scrubHint=document.getElementById("usedcar-scrubHint");
var reducedMotion=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var scrubbing=false;
function clamp01(v){return Math.min(1,Math.max(0,v));}
function renderScrub(){
if(view.hidden || !view.classList.contains("scrub-on"))return;
var total=scrubWrap.offsetHeight-window.innerHeight;
var p=1;
if(!reducedMotion&&total>0){p=clamp01(-scrubWrap.getBoundingClientRect().top/total);}
var N=scrubFrames.length;
var pos=p*(N-1);
scrubFrames.forEach(function(f,i){
var o=clamp01(1-Math.abs(pos-i));
f.style.opacity=o;
var t=clamp01(pos-i+1);
f.style.transform="scale("+(1+0.07*t)+")";
});
scrubCaps.forEach(function(c,i){
var o=clamp01(1-Math.abs(pos-i)*1.7);
c.style.opacity=o;
c.style.transform="translateY("+((1-o)*16)+"px)";
});
var fo=clamp01((pos-(N-1.6))/0.6);
scrubFinal.style.opacity=fo;
scrubFinal.style.display=fo>0?"flex":"none";
scrubFinal.style.pointerEvents=fo>0.5?"auto":"none";
scrubFinalShade.style.opacity=fo;
scrubDots.forEach(function(d,i){d.classList.toggle("usedcar-on",i===Math.round(pos));});
scrubHint.style.opacity=p<0.03?"0.9":"0";
scrubbing=(p>0.001&&p<0.995&&!reducedMotion);
topbarEl.classList.toggle("usedcar-scrub-hide",scrubbing);
if(scrubbing){scta.classList.remove("usedcar-show");}
}
var scrubTick=false;
function onScrollScrub(){if(!scrubTick){scrubTick=true;requestAnimationFrame(function(){scrubTick=false;renderScrub();});}}
window.addEventListener("scroll",onScrollScrub,{passive:true});
window.addEventListener("resize",onScrollScrub);

if(reducedMotion){scrubWrap.style.height="100svh";}
renderScrub();

        // ---------- usedcar: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-usedcarto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-usedcarto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 10 ---- */
(function(){
try{

        var estate_View = document.getElementById("view-estate");
        if (!estate_View) return; /* 独立ページ化: 他Baseのページでは動かさない */
"use strict";
/* ---------------- data ---------------- */
var estate_PROPS = [
{id:"r1",type:"rent",kind:"マンション",isNew:true,name:"パークハイツ大宮 302号室",price:78000,layout:"1LDK",size:42.5,
area:"大宮区",addr:"さいたま市大宮区桜木町3丁目",station:"大宮駅",walk:6,img:"/base/assets/9db52cbfd981a0f3.jpg",
built:"2016年3月",floor:"3階／5階建",mgmt:5000,deposit:"1ヶ月",key:"1ヶ月",
feats:["駅近","オートロック","浴室乾燥機","宅配ボックス","2口コンロ"],
desc:"大宮駅西口から徒歩6分、日当たりの良い南向きの1LDKです。スーパー・コンビニが徒歩3分圏内にそろい、初めての一人暮らしにも、テレワーク中心の単身赴任にもおすすめ。オートロック・宅配ボックス完備で、留守がちな方も安心です。",
points:["南向き・角部屋で日当たり良好","浴室乾燥機付きで雨の日の洗濯も安心","駅前の商業施設まで徒歩圏内"]},
{id:"r2",type:"rent",kind:"マンション",isNew:false,name:"グリーンテラス大宮 205号室",price:92000,layout:"2LDK",size:55.2,
area:"大宮区",addr:"さいたま市大宮区吉敷町2丁目",station:"大宮駅",walk:9,img:"/base/assets/7f3a0fd0e421c332.jpg",
built:"2011年8月",floor:"2階／4階建",mgmt:6000,deposit:"1ヶ月",key:"1ヶ月",
feats:["南向き","追い焚き機能","ペット相談可","駐輪場あり"],
desc:"落ち着いた住宅街にある2LDK。リビングは約11帖あり、カップルや小さなお子さまのいるご家庭にも。近くの氷川参道は緑が多く、週末の散歩コースにぴったりです。ペットは小型犬1匹まで相談可能です。",
points:["氷川参道まで徒歩5分の緑豊かな環境","追い焚き・浴室暖房付き","小学校まで徒歩7分"]},
{id:"r3",type:"rent",kind:"マンション",isNew:true,name:"サンライズマンション大宮 701号室",price:120000,layout:"3LDK",size:68.4,
area:"北区",addr:"さいたま市北区宮原町1丁目",station:"北大宮駅",walk:4,img:"/base/assets/85c0b26edbed80c5.webp",
built:"2009年5月",floor:"7階／10階建",mgmt:8000,deposit:"2ヶ月",key:"1ヶ月",
feats:["最上階寄り","眺望良好","食洗機","ウォークインクローゼット"],
desc:"北大宮駅から徒歩4分、7階南向きで眺望の良い3LDKです。大宮公園が近く、休日は家族でピクニックも。食器洗い乾燥機やウォークインクローゼットなど、設備も充実しています。",
points:["7階・南向きで陽当たりと眺望が良好","大宮公園まで徒歩8分","収納たっぷりのWIC付き"]},
{id:"r4",type:"rent",kind:"アパート",isNew:false,name:"メゾン・ド・すまいる 101号室",price:56000,layout:"1K",size:25.8,
area:"大宮区",addr:"さいたま市大宮区大成町3丁目",station:"大宮駅",walk:12,img:"/base/assets/a6903f3e822494b2.webp",
built:"2019年10月",floor:"1階／2階建",mgmt:3000,deposit:"0ヶ月",key:"1ヶ月",
feats:["敷金なし","築浅","ネット無料","バストイレ別"],
desc:"敷金なしで初期費用を抑えられる築浅1K。インターネット無料なので、入居後すぐにテレワークも始められます。バス・トイレ別、独立洗面台付きで、身支度もスムーズです。",
points:["敷金0ヶ月で初期費用を節約","インターネット利用料 無料","独立洗面台・バストイレ別"]},
{id:"r5",type:"rent",kind:"マンション",isNew:false,name:"コンフォート大宮東 408号室",price:84000,layout:"2DK",size:48.0,
area:"大宮区",addr:"さいたま市大宮区高鼻町1丁目",station:"大宮公園駅",walk:7,img:"/base/assets/ea4602d39228bcee.jpg",
built:"2014年2月",floor:"4階／6階建",mgmt:5000,deposit:"1ヶ月",key:"0ヶ月",
feats:["礼金なし","システムキッチン","オートロック","エレベーター"],
desc:"礼金なしの2DK。広めのシステムキッチンは料理好きの方に好評です。大宮公園駅から徒歩7分、静かな住環境ながら大宮駅へも自転車で約10分とアクセス良好です。",
points:["礼金0ヶ月","3口コンロのシステムキッチン","大宮公園の緑が身近"]},
{id:"r6",type:"rent",kind:"アパート",isNew:false,name:"ハイツ桜木 202号室",price:63000,layout:"1DK",size:30.1,
area:"大宮区",addr:"さいたま市大宮区桜木町4丁目",station:"大宮駅",walk:10,img:"/base/assets/1f2ef9452742c573.jpg",
built:"2017年6月",floor:"2階／2階建",mgmt:4000,deposit:"1ヶ月",key:"1ヶ月",
feats:["角部屋","ダイニング付き","収納充実"],
desc:"ダイニングのある1DK。食事とくつろぎのスペースを分けられるので、在宅ワークの日もオンオフを切り替えやすい間取りです。角部屋で風通しも良好です。",
points:["6帖のダイニングキッチン","角部屋・2面採光","クローゼット＋押入れの二重収納"]},
{id:"r7",type:"rent",kind:"マンション",isNew:true,name:"ルミエール大宮 1105号室",price:145000,layout:"2LDK",size:62.3,
area:"大宮区",addr:"さいたま市大宮区桜木町1丁目",station:"大宮駅",walk:3,img:"/base/assets/5d0c26ed46e95b5a.jpg",
built:"2020年11月",floor:"11階／14階建",mgmt:10000,deposit:"2ヶ月",key:"1ヶ月",
feats:["駅徒歩3分","タワーマンション","コンシェルジュ","床暖房"],
desc:"大宮駅徒歩3分のタワーマンション高層階。コンシェルジュサービスやゲストルームなど共用施設が充実し、ホテルのような暮らしが叶います。新幹線通勤の方にもおすすめです。",
points:["大宮駅まで徒歩3分の好立地","11階からの眺望を楽しめるリビング","床暖房・浴室乾燥など設備充実"]},
{id:"r8",type:"rent",kind:"マンション",isNew:false,name:"ファミーユ宮原 301号室",price:71000,layout:"2LDK",size:52.6,
area:"北区",addr:"さいたま市北区宮原町3丁目",station:"宮原駅",walk:8,img:"/base/assets/85c0b26edbed80c5.webp",
built:"2008年4月",floor:"3階／5階建",mgmt:5000,deposit:"1ヶ月",key:"1ヶ月",
feats:["ファミリー向け","駐車場あり","追い焚き機能"],
desc:"宮原駅徒歩8分、子育て世帯に人気のエリアの2LDKです。近隣には大型スーパーや小児科があり、生活のしやすさが魅力。敷地内駐車場も空きがあります（月額8,000円）。",
points:["小・中学校が徒歩圏内","敷地内駐車場あり","周辺に生活施設が充実"]},

{id:"b1",type:"buy",kind:"戸建て",isNew:true,name:"大宮区三橋 中古戸建て",price:39800000,layout:"4LDK",size:98.4,land:105.2,
area:"大宮区",addr:"さいたま市大宮区三橋2丁目",station:"大宮駅",walk:0,bus:"バス12分 停歩3分",img:"/base/assets/f6a264ed1c848878.jpg",
built:"2013年6月",feats:["駐車2台可","庭付き","リフォーム済","南道路"],
desc:"閑静な住宅街の角地にある4LDK中古戸建て。2024年に水回りを中心にリフォーム済みで、きれいにお使いいただけます。南側道路で日当たりが良く、庭では家庭菜園も楽しめます。",
points:["2024年リフォーム済（キッチン・浴室・トイレ）","角地・南道路で日当たり良好","カースペース2台分"]},
{id:"b2",type:"buy",kind:"マンション",isNew:false,name:"グランドメゾン浦和常盤 603号室",price:45800000,layout:"3LDK",size:75.6,
area:"浦和区",addr:"さいたま市浦和区常盤9丁目",station:"浦和駅",walk:9,img:"/base/assets/85c0b26edbed80c5.webp",
built:"2015年9月",floor:"6階／11階建",feats:["文教地区","オートロック","宅配ボックス"],
desc:"浦和の文教地区・常盤エリアの3LDK。人気の小学校区で、子育て世帯から高い支持のある立地です。共用部は管理が行き届いており、ペット飼育可（規約あり）のマンションです。",
points:["人気の常盤小学校区","管理体制良好・大規模修繕実施済","浦和駅まで徒歩9分"]},
{id:"b3",type:"buy",kind:"戸建て",isNew:true,name:"北区宮原町 新築戸建て",price:42900000,layout:"4LDK",size:101.5,land:112.8,
area:"北区",addr:"さいたま市北区宮原町2丁目",station:"宮原駅",walk:11,img:"/base/assets/214e57333dfa6bf4.webp",
built:"2026年1月（新築）",feats:["新築","食洗機","床暖房","駐車2台可"],
desc:"2026年1月完成の新築戸建て。LDKは約18帖、家族が自然と集まる間取りです。食洗機・浴室暖房乾燥機など最新設備を標準装備。住宅性能評価取得で、長期優良住宅の認定も受けています。",
points:["長期優良住宅・住宅性能評価取得","全室LED照明・複層ガラス","宮原駅まで徒歩11分"]},
{id:"b4",type:"buy",kind:"マンション",isNew:false,name:"シティタワーさいたま新都心 1502号室",price:56800000,layout:"3LDK",size:80.2,
area:"中央区",addr:"さいたま市中央区新都心",station:"さいたま新都心駅",walk:5,img:"/base/assets/9db52cbfd981a0f3.jpg",
built:"2018年3月",floor:"15階／20階建",feats:["高層階","駅近","眺望良好","24時間ゴミ出し可"],
desc:"さいたま新都心駅徒歩5分、15階の3LDK。リビングからは富士山が見える日もあります。けやきひろばや大型商業施設が徒歩圏で、都市生活を満喫できる立地です。",
points:["15階・南西向きで眺望良好","商業施設・映画館まで徒歩圏","ディスポーザー・床暖房完備"]},
{id:"b5",type:"buy",kind:"戸建て",isNew:false,name:"見沼区東大宮 中古戸建て",price:27800000,layout:"3LDK",size:89.1,land:128.4,
area:"見沼区",addr:"さいたま市見沼区東大宮5丁目",station:"東大宮駅",walk:10,img:"/base/assets/f6a264ed1c848878.jpg",
built:"2005年7月",feats:["広い庭","駐車2台可","閑静な住宅街"],
desc:"土地128㎡のゆとりある中古戸建て。庭が広く、ドッグランや家庭菜園にも使えます。見沼田んぼの緑が近く、のびのびと暮らしたいご家庭におすすめです。内装リフォームのご相談も承ります。",
points:["土地128㎡・庭付きのゆとり設計","見沼の自然が身近な環境","価格のご相談はお気軽にどうぞ"]},
{id:"b6",type:"buy",kind:"土地",isNew:false,name:"大宮区大成町 売地",price:24800000,layout:"—",size:0,land:132.5,
area:"大宮区",addr:"さいたま市大宮区大成町2丁目",station:"大宮駅",walk:14,img:"/base/assets/51f39e7e561efeec.jpg",
built:"—",feats:["更地","建築条件なし","南向き"],
desc:"大宮駅徒歩14分、建築条件なしの更地です。約40坪・南向きの整形地で、自由設計の注文住宅に最適。建築会社のご紹介も可能です。上下水道・都市ガス引き込み済み。",
points:["建築条件なし・お好きなハウスメーカーで建築可","整形地・間口約10m","インフラ引き込み済み"]}
];

var estate_VOICES = [
{init:"T",who:"T・S 様（30代・ご夫婦）",meta:"賃貸でご成約／大宮区",stars:5,
text:"転勤で初めて大宮に住むことになり、土地勘ゼロからのスタートでした。高橋さんが通勤・買い物・治安のことまで含めてエリアを説明してくれて、安心して決められました。内見のときに近くのスーパーや病院まで一緒に歩いて確認してくれたのが印象的でした。"},
{init:"K",who:"K・M 様（40代・ご家族）",meta:"戸建てをご購入／北区",stars:5,
text:"子どもの小学校入学前に、と焦っていた住み替え。佐藤さんが資金計画から一緒に考えてくれて、無理のない予算で希望の学区内に購入できました。売り主さんとの交渉も粘り強くやっていただき、本当に感謝しています。"},
{init:"S",who:"S・Y 様（60代・ご夫婦）",meta:"ご実家をご売却／見沼区",stars:5,
text:"相続した実家の売却をお願いしました。他社では「とにかく早く売りましょう」という感じでしたが、鈴木さんは思い出の詰まった家だという気持ちを汲んでくれて、丁寧に進めてくれました。結果的に希望に近い価格で、良い方に買っていただけました。"},
{init:"A",who:"A・N 様（20代・お一人）",meta:"賃貸でご成約／大宮区",stars:4,
text:"初めての一人暮らしで分からないことだらけでしたが、初期費用の内訳や契約の流れを一つひとつ説明してもらえました。ネットで見た物件が埋まっていたときも、条件の近い物件をすぐに何件か提案してくれて、結果的に最初の候補より良いお部屋に出会えました。"},
{init:"W",who:"W・H 様（50代・ご夫婦）",meta:"マンションをご売却／浦和区",stars:5,
text:"住み替えに伴うマンション売却でした。査定の根拠を成約事例でしっかり示してくれたので納得してお任せでき、販売中も週に一度は進捗を報告してくれました。購入と売却のタイミング調整も上手くいき、仮住まいなしで引っ越せました。"}
];

var estate_NEWS = [
{date:"2026.12.01",cat:"お知らせ",text:"年末年始の営業について：12月29日（火）〜1月4日（月）は休業いたします。お問い合わせへの返信は1月5日以降となります。"},
{date:"2026.11.24",cat:"物件情報",text:"大宮区三橋の中古戸建て（リフォーム済・4LDK）を新規掲載しました。内見予約受付中です。"},
{date:"2026.11.15",cat:"地域情報",text:"大宮公園の紅葉が見頃です。お部屋探しのついでに、氷川参道のお散歩はいかがでしょうか。スタッフおすすめのカフェもご紹介します。"},
{date:"2026.11.02",cat:"お知らせ",text:"売却の無料査定キャンペーン実施中。11月〜12月にお申し込みの方に、大宮エリアの最新成約事例レポートを差し上げます。"},
{date:"2026.10.18",cat:"物件情報",text:"北区宮原町の新築戸建て（全2棟）の販売を開始しました。モデルハウスの見学予約も承っています。"}
];

/* ---------------- helpers ---------------- */
function estate_yen(n){return n.toLocaleString("ja-JP");}
function estate_priceText(p){
if(p.type==="rent") return estate_yen(p.price)+"<small> 円／月</small>";
var man = p.price/10000;
return estate_yen(man)+"<small> 万円</small>";
}
function estate_accessText(p){
if(p.bus) return p.station+" "+p.bus;
return p.station+" 徒歩"+p.walk+"分";
}
function estate_cardHTML(p){
var chips = "";
if(p.isNew) chips += '<span class="estate-chip estate-new">NEW</span>';
chips += '<span class="estate-chip estate-green">'+p.kind+'</span>';
if(p.type==="rent") chips += '<span class="estate-chip">'+p.layout+'</span>';
var sizeLine = p.type==="buy" && p.kind==="土地"
? "<span>土地 <b>"+p.land+"㎡</b></span>"
: "<span>間取り <b>"+p.layout+"</b></span><span>広さ <b>"+p.size+"㎡</b></span>";
return '<article class="estate-card" onclick="location.hash=\'#/base/estate/detail/'+p.id+'\'" tabindex="0" role="link" aria-label="'+p.name+'の詳細を見る">'
+'<div class="estate-ph"><img src="'+p.img+'" alt="'+p.name+'の写真" loading="lazy" /><div class="estate-tagrow">'+chips+'</div></div>'
+'<div class="estate-body"><h3>'+p.name+'</h3>'
+'<div class="estate-price">'+estate_priceText(p)+'</div>'
+'<div class="estate-spec">'+sizeLine+'<span>'+estate_accessText(p)+'</span></div>'
+'<div class="estate-spec"><span>'+p.addr+'</span></div>'
+'<div class="estate-feat">'+p.feats.slice(0,3).map(function(f){return "<span>"+f+"</span>";}).join("")+'</div>'
+'</div></article>';
}
function estate_voiceHTML(v){
var stars = "★★★★★".slice(0,v.stars) + "☆☆☆☆☆".slice(0,5-v.stars);
return '<div class="estate-voice"><div class="estate-who"><span class="estate-avatar">'+v.init+'</span>'
+'<span><b>'+v.who+'</b><span>'+v.meta+'</span></span></div>'
+'<div class="estate-stars" aria-label="満足度 '+v.stars+'／5">'+stars+'</div><p>'+v.text+'</p></div>';
}
function estate_newsHTML(n){
return '<div class="estate-news-item"><time>'+n.date+'</time><span class="estate-cat">'+n.cat+'</span><p>'+n.text+'</p></div>';
}
function estate_renderList(el, arr){
var box = document.getElementById(el);
box.innerHTML = arr.length? arr.map(estate_cardHTML).join(""): '<div class="estate-empty">条件に合う物件が見つかりませんでした。条件を広げてお試しください。</div>';
}

/* ---------------- search / filters ---------------- */
var estate_searchTab = "rent";
function estate_setSearchTab(t){
estate_searchTab = t;
document.getElementById("estate-tab-rent").classList.toggle("estate-on", t==="rent");
document.getElementById("estate-tab-buy").classList.toggle("estate-on", t==="buy");
var label = document.getElementById("estate-s-price-label");
var sel = document.getElementById("estate-s-price");
if(t==="rent"){
label.firstChild.textContent = "家賃（上限）";
sel.innerHTML = '<option value="">上限なし</option><option value="60000">6万円まで</option><option value="80000">8万円まで</option><option value="100000">10万円まで</option><option value="130000">13万円まで</option>';
} else {
label.firstChild.textContent = "価格（上限）";
sel.innerHTML = '<option value="">上限なし</option><option value="30000000">3,000万円まで</option><option value="40000000">4,000万円まで</option><option value="50000000">5,000万円まで</option><option value="60000000">6,000万円まで</option>';
}
}
function estate_matchKw(p, kw){
if(!kw) return true;
var hay = p.name + " " + p.feats.join(" ") + " " + p.layout + " " + p.kind + " " + p.area + " " + p.station;
var hayLoose = hay.replace(/相談/g, "");
return kw.split(/[\s　]+/).filter(Boolean).every(function(w){ return hay.indexOf(w) >= 0 || hayLoose.indexOf(w) >= 0;});
}
function estate_filterProps(type, f){
return estate_PROPS.filter(function(p){
if(p.type!== type) return false;
if(f.area && p.area!== f.area) return false;
if(f.station && p.station!== f.station) return false;
if(f.price && p.price > Number(f.price)) return false;
if(f.layout && p.layout!== f.layout) return false;
if(f.kind && p.kind!== f.kind) return false;
if(f.kw &&!estate_matchKw(p, f.kw)) return false;
return true;
});
}
function estate_doSearch(){
var f = {
area: document.getElementById("estate-s-area").value,
station: document.getElementById("estate-s-station").value,
price: document.getElementById("estate-s-price").value,
layout: document.getElementById("estate-s-layout").value,
kw: document.getElementById("estate-s-kw").value
};
estate_pendingFilter = { type: estate_searchTab, f: f};
location.hash = "#/base/estate/" + estate_searchTab;
estate_applyPending();
}
var estate_pendingFilter = null;
function estate_applyPending(){
if(!estate_pendingFilter) return;
var t = estate_pendingFilter.type, f = estate_pendingFilter.f;
if(t === "rent"){
document.getElementById("estate-f-rent-area").value = f.area || "";
document.getElementById("estate-f-rent-price").value = (f.price && Number(f.price) < 1000000)? f.price: "";
document.getElementById("estate-f-rent-layout").value = f.layout || "";
document.getElementById("estate-f-rent-kw").value = f.kw || "";
} else {
document.getElementById("estate-f-buy-area").value = f.area || "";
document.getElementById("estate-f-buy-price").value = (f.price && Number(f.price) >= 1000000)? f.price: "";
document.getElementById("estate-f-buy-kw").value = f.kw || "";
}
estate_pendingFilter = null;
estate_applyFilter(t);
}
function estate_applyFilter(type){
var f, countEl;
if(type === "rent"){
f = { area: document.getElementById("estate-f-rent-area").value,
price: document.getElementById("estate-f-rent-price").value,
layout: document.getElementById("estate-f-rent-layout").value,
kw: document.getElementById("estate-f-rent-kw").value};
countEl = "estate-rent-count";
estate_renderList("estate-rent-list", estate_filterProps("rent", f));
} else {
f = { area: document.getElementById("estate-f-buy-area").value,
price: document.getElementById("estate-f-buy-price").value,
kind: document.getElementById("estate-f-buy-kind").value,
kw: document.getElementById("estate-f-buy-kw").value};
countEl = "estate-buy-count";
estate_renderList("estate-buy-list", estate_filterProps("buy", f));
}
var n = estate_filterProps(type, f).length;
document.getElementById(countEl).textContent = "該当物件 " + n + " 件";
}

/* ---------------- detail ---------------- */
var estate_GALLERY_EXTRA = ["/base/assets/5d0c26ed46e95b5a.jpg","/base/assets/1f2ef9452742c573.jpg","/base/assets/ea4602d39228bcee.jpg"];
function estate_planSVG(p){
var rooms;
if(p.layout === "1K" || p.layout === "1DK") rooms = [["洋室",150,20,180,110],["K/DK",20,20,120,110],["玄関",20,145,90,55],["浴室・WC",120,145,110,55]];
else if(p.layout === "3LDK" || p.layout === "4LDK") rooms = [["LDK",150,15,185,120],["洋室",20,15,120,80],["洋室",20,105,120,80],["和室／洋室",150,145,90,60],["浴室・WC",250,145,85,60]];
else rooms = [["LDK",140,15,195,115],["洋室",20,15,110,115],["洋室",20,140,110,65],["玄関",140,140,80,65],["浴室・WC",230,140,105,65]];
var boxes = rooms.map(function(r){
return '<rect x="'+r[1]+'" y="'+r[2]+'" width="'+r[3]+'" height="'+r[4]+'" rx="4" fill="var(--estate-green-tint)" stroke="var(--estate-green)" stroke-width="1.5"/>'
+'<text x="'+(r[1]+r[3]/2)+'" y="'+(r[2]+r[4]/2+5)+'" text-anchor="middle" font-size="14" font-weight="700" fill="var(--estate-green-deep)">'+r[0]+'</text>';
}).join("");
return '<svg viewBox="0 0 355 220" role="img" aria-label="'+p.layout+'の間取りイメージ">'+boxes+'</svg>'
+'<p style="margin:8px 0 0;font-size:.78rem;color:var(--estate-ink-soft)">※間取りはイメージです。詳細はお問い合わせください。</p>';
}
function estate_renderDetail(id){
var p = null;
estate_PROPS.forEach(function(x){ if(x.id === id) p = x;});
if(!p){ location.hash = "#/base/estate"; return;}
document.getElementById("estate-crumb-list").href = "#/base/estate/" + p.type;
document.getElementById("estate-crumb-list").textContent = p.type === "rent"? "賃貸物件": "売買物件";
document.getElementById("estate-crumb-name").textContent = p.name;
var gallery = [p.img].concat(estate_GALLERY_EXTRA.filter(function(g){ return g!== p.img;})).slice(0,3);
var rows = "";
function row(k, v){ rows += "<tr><th>"+k+"</th><td>"+v+"</td></tr>";}
row("所在地", p.addr);
row("交通", estate_accessText(p) + "（" + p.station + "）");
row("間取り", p.layout);
if(p.size) row(p.kind === "土地"? "面積": "専有面積", p.size + "㎡");
if(p.land) row("土地面積", p.land + "㎡");
row("築年月", p.built);
if(p.floor) row("所在階／構造", p.floor);
if(p.type === "rent"){
row("管理費・共益費", estate_yen(p.mgmt) + "円／月");
row("敷金", p.deposit); row("礼金", p.key);
row("入居可能日", "相談（即入居可の物件もございます）");
} else {
row("管理費等", p.kind === "マンション"? "月額 12,400円／修繕積立金 月額 13,900円": "—");
row("駐車場", p.feats.join(" ").indexOf("駐車") >= 0? "あり（敷地内）": "近隣に月極駐車場あり");
}
row("取引態様", "仲介");
var priceBlock = p.type === "rent"
? '<div class="estate-detail-price">'+estate_yen(p.price)+'<small> 円／月（管理費 '+estate_yen(p.mgmt)+'円）</small></div>'
: '<div class="estate-detail-price">'+estate_yen(p.price/10000)+'<small> 万円（税込）</small></div>';
document.getElementById("estate-detail-body").innerHTML =
'<h1 style="font-size:clamp(1.4rem,4.6vw,2rem);font-weight:900;margin-top:10px">'+p.name+'</h1>'
+ '<div class="estate-detail-grid"><div>'
+ '<div class="estate-gallery"><div class="estate-main"><img id="detail-main" src="'+gallery[0]+'" alt="'+p.name+'の写真" /></div>'
+ '<div class="estate-thumbs">'+gallery.map(function(g,i){
return '<button type="button" class="'+(i===0?"on":"")+'" onclick="estate_swapPhoto(this,\''+g+'\')" aria-label="写真'+(i+1)+'を表示"><img src="'+g+'" alt="" loading="lazy" /></button>';
}).join("")+'</div></div>'
+ '<section class="estate-block"><div class="estate-sec-head"><h2 style="font-size:1.25rem">物件のご紹介</h2></div>'
+ '<p style="margin:0">'+p.desc+'</p>'
+ '<div class="estate-feat" style="margin-top:12px">'+p.feats.map(function(f){return "<span>"+f+"</span>";}).join("")+'</div>'
+ '<h3 style="margin:20px 0 8px;font-size:1.05rem">担当者のおすすめポイント</h3>'
+ '<ul style="margin:0;padding-left:1.2em">'+p.points.map(function(t){return "<li>"+t+"</li>";}).join("")+'</ul>'
+ '</section>'
+ '<section class="estate-block"><div class="estate-sec-head"><h2 style="font-size:1.25rem">間取り</h2></div>'
+ '<div class="estate-plan-box">'+estate_planSVG(p)+'</div></section>'
+ '</div>'
+ '<div><div class="estate-sticky-cta">'+priceBlock
+ '<div class="estate-spec" style="margin:8px 0 14px"><span>間取り <b>'+p.layout+'</b></span><span>'+estate_accessText(p)+'</span><span>'+p.addr+'</span></div>'
+ '<a class="estate-btn estate-block" href="#/base/estate/contact" onclick="estate_prefillContact(\''+p.name.replace(/'/g,"")+'\')">この物件について問い合わせる</a>'
+ '<p style="font-size:.8rem;color:var(--estate-ink-soft);margin:10px 0 0">内見のご予約もフォームから承ります。空室状況は日々変わりますので、まずはお気軽にご連絡ください。</p>'
+ '</div>'
+ '<section class="estate-block"><div class="estate-sec-head"><h2 style="font-size:1.25rem">物件概要</h2></div>'
+ '<table class="estate-spec-table">'+rows+'</table></section>'
+ '</div></div>';
var similar = estate_PROPS.filter(function(x){ return x.type === p.type && x.id!== p.id;}).slice(0,3);
estate_renderList("estate-detail-similar", similar);
window.scrollTo(0,0);
}
function estate_swapPhoto(btn, src){
document.getElementById("detail-main").src = src;
var sibs = btn.parentNode.querySelectorAll("button");
for(var i=0;i<sibs.length;i++) sibs[i].classList.remove("estate-on");
btn.classList.add("estate-on");
}
function estate_prefillContact(name){
setTimeout(function(){
document.getElementById("estate-c-prop").value = name;
document.getElementById("estate-c-type").value = "物件について";
}, 60);
}

/* ---------------- forms (mailto) ---------------- */
function estate_bindMailForm(formId, sentId, subjectPrefix){
var form = document.getElementById(formId);
form.addEventListener("submit", function(e){
e.preventDefault();
var fd = new FormData(form);
var lines = [];
fd.forEach(function(v, k){ if(String(v).trim()) lines.push(k + "：" + v);});
var body = encodeURIComponent(lines.join("\n"));
var subject = encodeURIComponent(subjectPrefix);
window.location.href = "mailto:info@example.com?subject=" + subject + "&body=" + body;
form.hidden = true;
document.getElementById(sentId).hidden = false;
});
}

/* ---------------- router ---------------- */
var estate_ROUTES = ["home","rent","buy","detail","sell","voices","company","news","contact"];
function estate_route(){
var parts = (location.hash || "").split("/");
var name = parts[3] || "home";
if(estate_ROUTES.indexOf(name) < 0) name = "home";
var navKey = name === "detail"? "": name;
document.querySelectorAll("[data-nav]").forEach(function(a){
a.classList.toggle("estate-on", a.getAttribute("data-nav") === navKey);
});
if(name === "detail") estate_renderDetail(parts[4]);
else if(name === "rent" || name === "buy"){ estate_applyPending(); }
estate_updateScrub();
}
window.addEventListener("hashchange", estate_route);

/* ---------------- scrub hero ---------------- */
var estate_scrubWrap = document.getElementById("estate-scrubWrap");
var estate_plainHero = document.getElementById("estate-plainHero");
var estate_scrubFrames = estate_scrubWrap.querySelectorAll(".estate-scrub-frame");
var estate_scrubCaps = estate_scrubWrap.querySelectorAll(".estate-scrub-cap");
var estate_scrubDots = document.querySelectorAll("#estate-scrubProg i");
var estate_scrubFinal = document.getElementById("estate-scrubFinal");
var estate_scrubHint = document.getElementById("estate-scrubHint");
var estate_scrubMode = true;

document.getElementById("estate-scrubSkip").addEventListener("click", function(){ location.hash = "#/base/estate"; });
function estate_updateScrub(){
if(estate_View.hidden || !estate_View.classList.contains("scrub-on")){ estate_View.classList.remove("estate-scrubbing"); return;}
var homeG = document.getElementById("estate-view-home");
if(!homeG || homeG.hidden){ estate_View.classList.remove("estate-scrubbing"); return;}
var rect = estate_scrubWrap.getBoundingClientRect();
var total = estate_scrubWrap.offsetHeight - window.innerHeight;
var scrolled = Math.min(Math.max(-rect.top, 0), Math.max(total, 1));
var p = total > 0? scrolled / total: 0;
var n = estate_scrubFrames.length;
var fp = p * (n - 1);
estate_scrubFrames.forEach(function(f, i){ f.style.opacity = String(Math.max(0, 1 - Math.abs(fp - i)));});
var idx = Math.min(n - 1, Math.round(fp));
estate_scrubCaps.forEach(function(c, i){ c.classList.toggle("estate-on", i === idx && p < 0.965);});
estate_scrubDots.forEach(function(d, i){ d.classList.toggle("estate-on", i <= idx);});
var fo = Math.min(1, Math.max(0, (p - 0.90) / 0.08));
estate_scrubFinal.style.opacity = String(fo);
estate_scrubFinal.style.pointerEvents = fo > 0.6? "auto": "none";
estate_scrubHint.style.opacity = p < 0.04? "1": "0";
estate_View.classList.toggle("estate-scrubbing", rect.top <= 0 && rect.bottom > window.innerHeight * 0.55);
}
window.addEventListener("scroll", estate_updateScrub, {passive:true});
window.addEventListener("resize", estate_updateScrub);

/* ---------------- init ---------------- */
estate_renderList("estate-home-rent", estate_PROPS.filter(function(p){ return p.type==="rent";}).slice(0,3));
estate_renderList("estate-home-buy", estate_PROPS.filter(function(p){ return p.type==="buy";}).slice(0,3));
document.getElementById("estate-home-voices").innerHTML = estate_VOICES.slice(0,2).map(estate_voiceHTML).join("");
document.getElementById("estate-voice-list").innerHTML = estate_VOICES.map(estate_voiceHTML).join("");
document.getElementById("estate-home-news").innerHTML = estate_NEWS.slice(0,3).map(estate_newsHTML).join("");
document.getElementById("estate-news-list").innerHTML = estate_NEWS.map(estate_newsHTML).join("");
estate_renderList("estate-rent-list", estate_PROPS.filter(function(p){ return p.type==="rent";}));
estate_renderList("estate-buy-list", estate_PROPS.filter(function(p){ return p.type==="buy";}));
document.getElementById("estate-rent-count").textContent = "該当物件 " + estate_PROPS.filter(function(p){return p.type==="rent";}).length + " 件";
document.getElementById("estate-buy-count").textContent = "該当物件 " + estate_PROPS.filter(function(p){return p.type==="buy";}).length + " 件";
estate_bindMailForm("estate-contact-form", "estate-contact-sent", "お問い合わせ");
estate_bindMailForm("estate-sell-form", "estate-sell-sent", "売却・無料査定の申し込み");
estate_route();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 11 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-soba");
          if (!view) return;

(function () {
// 本日の日付を表示（閲覧日ベース）
var d = new Date();
var w = ["日", "月", "火", "水", "木", "金", "土"][d.getDay()];
var el = document.getElementById("soba-todayDate");
if (el) el.textContent = (d.getMonth() + 1) + "月" + d.getDate() + "日（" + w + "）";

// モバイルナビ
var toggle = document.getElementById("soba-navToggle");
var mnav = document.getElementById("soba-mobileNav");
toggle.addEventListener("click", function () {
var open = mnav.classList.toggle("soba-open");
toggle.setAttribute("aria-expanded", open? "true": "false");
toggle.textContent = open? "✕": "☰";
});
mnav.addEventListener("click", function (e) {
if (e.target.tagName === "A") {
mnav.classList.remove("soba-open");
toggle.setAttribute("aria-expanded", "false");
toggle.textContent = "☰";
}
});

// お品書きタブ
var tabs = document.querySelectorAll(".soba-tabs [role=tab]");
tabs.forEach(function (tab) {
tab.addEventListener("click", function () {
tabs.forEach(function (t) {
t.setAttribute("aria-selected", "false");
document.getElementById("panel-" + t.getAttribute("data-tab")).classList.remove("soba-active");
});
tab.setAttribute("aria-selected", "true");
document.getElementById("panel-" + tab.getAttribute("data-tab")).classList.add("soba-active");
});
});

// スクロールでふわりと表示
var targets = document.querySelectorAll(".soba-reveal");
if ("IntersectionObserver" in window) {
var io = new IntersectionObserver(function (entries) {
entries.forEach(function (en) {
if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target);}
});
}, { threshold: 0.08});
targets.forEach(function (t) { io.observe(t);});
} else {
targets.forEach(function (t) { t.classList.add("in");});
}

// お問い合わせ：入力内容からメールを作成
var form = document.getElementById("soba-contactForm");
form.addEventListener("submit", function (e) {
e.preventDefault();
var name = document.getElementById("soba-cf-name").value.trim();
var email = document.getElementById("soba-cf-email").value.trim();
var topic = document.getElementById("soba-cf-topic").value;
var date = document.getElementById("soba-cf-date").value;
var msg = document.getElementById("soba-cf-msg").value.trim();
var done = document.getElementById("soba-formDone");
if (!name ||!email ||!msg) {
done.textContent = "お名前・メールアドレス・内容は必須です。ご確認ください。";
done.classList.add("soba-show");
return;
}
var subject = "" + topic;
var body = "お名前：" + name + "\nメールアドレス：" + email + "\n種類：" + topic +
(date? "\nご希望日：" + date: "") + "\n\n" + msg;
window.location.href = "mailto:info@genan-soba.example.jp?subject=" +
encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
done.textContent = "メールアプリが開きます。内容をご確認のうえ送信してください。開かない場合は、お手数ですが内容をお控えのうえ、改めてお問い合わせください。";
done.classList.add("soba-show");
});

// ヒーロー：スクロール連動スクラブ（シズル感の6シーン）
var scrub = document.querySelector(".soba-hero-scrub");
var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
if (scrub && !reduceMotion) {
var scenes = scrub.querySelectorAll(".soba-scene");
var caps = scrub.querySelectorAll(".soba-scene-cap");
var heroIn = scrub.querySelector(".soba-hero-in");
var hint = document.getElementById("soba-scrollHint");
var barFill = document.getElementById("soba-scrubBarFill");
var N = scenes.length;
var ticking = false;
var scrubDirty = false;

function clamp01(v) { return v < 0? 0: (v > 1? 1: v); }

function renderScrub() {
ticking = false;
var on = !view.hidden && view.classList.contains("scrub-on");
scrub.classList.toggle("scrub-on", on);
if (!on) {
if (scrubDirty) {
scrubDirty = false;
scenes.forEach(function (sc) { sc.style.opacity = ""; sc.style.visibility = ""; var im = sc.querySelector("img"); if (im) im.style.transform = ""; });
caps.forEach(function (cp) { cp.style.opacity = ""; cp.style.transform = ""; });
heroIn.style.clipPath = ""; heroIn.style.pointerEvents = ""; heroIn.style.transform = "";
if (hint) hint.style.opacity = "";
if (barFill) barFill.style.width = "";
}
view.classList.remove("soba-scrubbing");
return;
}
scrubDirty = true;
var rect = scrub.getBoundingClientRect();
var vh = window.innerHeight;
var total = scrub.offsetHeight - vh;
var p = total > 0? clamp01(-rect.top / total): 0;
// スクラブ中（ピン留めされ、まだ終わっていない間）はヘッダーを隠す
var scrubbing = rect.top <= 0 && p < 1;
view.classList.toggle("soba-scrubbing", scrubbing);

var pos = p * (N - 1); // 0 〜 N-1 の連続位置
for (var i = 0; i < N; i++) {
var d = Math.abs(pos - i);
var o = clamp01(1 - (d - 0.55) / 0.45); // 見頃は不透明に保ち、境目でクロスフェード
var sc = scenes[i];
sc.style.opacity = o.toFixed(3);
sc.style.zIndex = String(1 + i);
sc.style.visibility = o <= 0? "hidden": "visible";
// シーン内ではゆっくり寄る（スクラブ感）
var local = clamp01(1 - d);
var img = sc.querySelector("img");
if (img) img.style.transform = "scale(" + (1.14 - 0.14 * local).toFixed(4) + ")";
// キャプションはシーンの見頃だけ出す
if (caps[i]) {
var co = clamp01((local - 0.35) / 0.45);
caps[i].style.opacity = co.toFixed(3);
caps[i].style.transform = "translateY(" + (14 * (1 - co)).toFixed(1) + "px)";
}
}
// 店名・リード・CTAは最終シーンへの遷移区間（pos 4.55〜5.0）でのみ表示する
var fadeStart = (N - 1) - 0.45; // 最終シーン位置（N-1=5）の 0.45 手前から
var fo = clamp01((pos - fadeStart) / 0.45);
heroIn.style.clipPath = "inset(" + ((1 - fo) * 100).toFixed(2) + "% 0 0 0)";
heroIn.style.pointerEvents = fo > 0.6? "auto": "none";
heroIn.style.transform = "translateY(" + (16 * (1 - fo)).toFixed(1) + "px)";
if (hint) hint.style.opacity = p > 0.02? "0": "1";
if (barFill) barFill.style.width = (p * 100).toFixed(2) + "%";
}
function onScrollScrub() {
if (!ticking) { ticking = true; window.requestAnimationFrame(renderScrub); }
}
window.addEventListener("scroll", onScrollScrub, { passive: true });
window.addEventListener("resize", onScrollScrub);
renderScrub();
} else if (scrub) {
// モーション低減設定：最終フレームをそのまま静止ヒーローとして表示
var allScenes = scrub.querySelectorAll(".soba-scene");
allScenes.forEach(function (sc, idx) {
sc.style.opacity = idx === allScenes.length - 1? "1": "0";
});
var hintEl = document.getElementById("soba-scrollHint");
if (hintEl) hintEl.style.display = "none";
}
})();

        // ---------- soba: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-sobato]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-sobato"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 12 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-sushi");
          if (!view) return;

(function(){
  // date labels
  var now = new Date();
  var days = ['日','月','火','水','木','金','土'];
  var label = (now.getMonth()+1) + '月' + now.getDate() + '日（' + days[now.getDay()] + '）';
  var tl = document.getElementById('sushi-todayLabel'); if(tl) tl.textContent = label;
  var cd = document.getElementById('sushi-catchDate'); if(cd) cd.textContent = label + 'の魚';
  var dateInput = document.getElementById('sushi-rDate');
  if(dateInput){
    var iso = now.toISOString().slice(0,10);
    dateInput.min = iso;
    var max = new Date(now.getTime() + 60*24*3600*1000).toISOString().slice(0,10);
    dateInput.max = max;
  }

  // mobile nav
  var burger = document.getElementById('sushi-burger');
  var nav = document.getElementById('sushi-mainNav');
  burger.addEventListener('click', function(){
    var open = nav.classList.toggle('sushi-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  nav.addEventListener('click', function(e){ if(e.target.tagName==='A'){ nav.classList.remove('sushi-open'); burger.setAttribute('aria-expanded','false'); } });

  // hero scrub: sizzle cuts crossfade with scroll; the last frame becomes the hero
  var scrubWrap = document.getElementById('sushi-scrubWrap');
  var scenes = scrubWrap ? Array.prototype.slice.call(scrubWrap.querySelectorAll('[data-scene]')) : [];
  var heroFinal = document.getElementById('sushi-heroFinal');
  var scrubBar = document.getElementById('sushi-scrubBar');
  var scrubNow = document.getElementById('sushi-scrubNow');
  var scrubHint = document.getElementById('sushi-scrubHint');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(scrubWrap && scenes.length > 1 && !reduceMotion){
    var SEG = 0.135; // each sizzle cut; the final scene keeps the rest of the scroll
    function clamp01(v){ return v < 0 ? 0 : (v > 1 ? 1 : v); }
    function band(v, a, b){ return clamp01((v - a) / (b - a)); }
    function renderScrub(){
      if(view.hidden || !view.classList.contains("scrub-on")) return;
      var rect = scrubWrap.getBoundingClientRect();
      var total = scrubWrap.offsetHeight - window.innerHeight;
      var p = total > 0 ? clamp01(-rect.top / total) : 0;
      var n = scenes.length;
      var t = 0, current = n - 1;
      for(var i = 0; i < n; i++){
        var w = (i === n - 1) ? (1 - SEG * (n - 1)) : SEG;
        var local = clamp01((p - t) / w);
        if(p >= t && p < t + w) current = i;
        var el = scenes[i];
        var fadeIn = (i === 0) ? 1 : band(local, 0, 0.22);
        var fadeOut = (i === n - 1) ? 1 : 1 - band(local, 0.78, 1);
        el.style.opacity = Math.min(fadeIn, fadeOut).toFixed(3);
        var sc = (i === n - 1) ? 1.07 - 0.07 * band(local, 0, 0.55) : 1.1 - 0.1 * local;
        el.style.transform = 'scale(' + sc.toFixed(4) + ')';
        var cap = el.querySelector('.sushi-scene-cap');
        if(cap){
          var capOp = Math.min(band(local, 0.14, 0.42), 1 - band(local, 0.7, 0.94));
          cap.style.opacity = capOp.toFixed(3);
          cap.style.transform = 'translateY(' + (16 * (1 - capOp)).toFixed(1) + 'px)';
        }
        t += w;
      }
      var finalLocal = clamp01((p - SEG * (n - 1)) / (1 - SEG * (n - 1)));
      var finOp = band(finalLocal, 0.36, 0.72);
      if(heroFinal){
        heroFinal.style.opacity = finOp.toFixed(3);
        heroFinal.style.transform = 'translateY(' + (20 * (1 - finOp)).toFixed(1) + 'px)';
        heroFinal.style.pointerEvents = finOp > 0.6 ? 'auto' : 'none';
      }
      if(scrubBar) scrubBar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
      if(scrubNow) scrubNow.textContent = ('0' + (current + 1)).slice(-2);
      if(scrubHint) scrubHint.style.opacity = p < 0.03 ? '1' : '0';
      view.classList.toggle('sushi-scrubbing', p > 0.005 && p < 0.998);
    }
    var scrubTick = false;
    function onScrubScroll(){
      if(scrubTick) return;
      scrubTick = true;
      window.requestAnimationFrame(function(){ renderScrub(); scrubTick = false; });
    }
    window.addEventListener('scroll', onScrubScroll, {passive: true});
    window.addEventListener('resize', onScrubScroll);
    renderScrub();
  }

  // menu tabs
  var tabs = document.querySelectorAll('.sushi-menu-tabs button');
  var panels = document.querySelectorAll('[data-panel]');
  tabs.forEach(function(btn){
    btn.addEventListener('click', function(){
      tabs.forEach(function(b){ b.setAttribute('aria-selected','false'); });
      btn.setAttribute('aria-selected','true');
      var cat = btn.getAttribute('data-cat');
      panels.forEach(function(p){ p.hidden = p.getAttribute('data-panel') !== cat; });
    });
  });

  // reveal on scroll
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(en){ if(en.isIntersecting){ en.target.classList.add('in'); io.unobserve(en.target); } });
    }, {threshold: 0.08});
    document.querySelectorAll('.sushi-reveal').forEach(function(el){ io.observe(el); });
  } else {
    document.querySelectorAll('.sushi-reveal').forEach(function(el){ el.classList.add('in'); });
  }

  // reservation form
  function fmtDate(v){
    if(!v) return '';
    var p = v.split('-'); var d = new Date(+p[0], +p[1]-1, +p[2]);
    return (+p[1]) + '月' + (+p[2]) + '日（' + days[d.getDay()] + '）';
  }
  document.getElementById('sushi-reserveForm').addEventListener('submit', function(e){
    e.preventDefault();
    var date = document.getElementById('sushi-rDate'), time = document.getElementById('sushi-rTime'),
        people = document.getElementById('sushi-rPeople'), course = document.getElementById('sushi-rCourse'),
        name = document.getElementById('sushi-rName'), mail = document.getElementById('sushi-rMail');
    var missing = [];
    [ [date,'ご希望日'], [time,'時間'], [people,'人数'], [name,'お名前'], [mail,'メールアドレス'] ].forEach(function(pair){
      if(!pair[0].value){ missing.push(pair[1]); pair[0].style.borderColor = 'var(--sushi-aka)'; }
      else { pair[0].style.borderColor = ''; }
    });
    var err = document.getElementById('sushi-reserveErr');
    if(missing.length){ err.textContent = '未入力の項目があります：' + missing.join('、'); err.style.display='block'; err.scrollIntoView({behavior:'smooth', block:'center'}); return; }
    if(mail.value.indexOf('@') < 1){ err.textContent = 'メールアドレスの形式をご確認ください'; err.style.display='block'; mail.focus(); return; }
    err.style.display='none';
    var s = document.getElementById('sushi-reserveSummary');
    s.textContent = name.value + ' 様 ／ ' + fmtDate(date.value) + ' ' + time.value + ' ／ ' + people.value + ' ／ ' + course.value + ' で承りました。確認のご連絡を ' + mail.value + ' へお送りします。';
    var done = document.getElementById('sushi-reserveDone');
    done.classList.add('sushi-show');
    done.scrollIntoView({behavior:'smooth', block:'center'});
  });

  // contact form
  document.getElementById('sushi-contactForm').addEventListener('submit', function(e){
    e.preventDefault();
    var name = document.getElementById('sushi-cName'), mail = document.getElementById('sushi-cMail'), msg = document.getElementById('sushi-cMsg');
    var missing = [];
    [ [name,'お名前'], [mail,'メールアドレス'], [msg,'内容'] ].forEach(function(pair){
      if(!pair[0].value){ missing.push(pair[1]); pair[0].style.borderColor = 'var(--sushi-aka)'; } else { pair[0].style.borderColor = ''; }
    });
    var err2 = document.getElementById('sushi-contactErr');
    if(missing.length){ err2.textContent = '未入力の項目があります：' + missing.join('、'); err2.style.display='block'; err2.scrollIntoView({behavior:'smooth', block:'center'}); return; }
    if(mail.value.indexOf('@') < 1){ err2.textContent = 'メールアドレスの形式をご確認ください'; err2.style.display='block'; mail.focus(); return; }
    err2.style.display='none';
    var done = document.getElementById('sushi-contactDone');
    done.classList.add('sushi-show');
    done.scrollIntoView({behavior:'smooth', block:'center'});
  });
})();

        // ---------- sushi: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-sushito]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-sushito"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 13 ---- */
(function(){
try{

        (function () {
          var view = document.getElementById("view-ramen");
          if (!view) return;
// ---- 営業中バッジ ----
(function () {
var badge = document.getElementById('ramen-openBadge');
var text = document.getElementById('ramen-openText');
function pad(n) { return (n < 10? '0': '') + n;}
function update() {
var now = new Date();
var day = now.getDay(); // 0=日
var mins = now.getHours() * 60 + now.getMinutes();
// 第3木曜の判定
var isThirdThu = day === 4 && Math.ceil(now.getDate() / 7) === 3;
var closed = day === 3 || isThirdThu;
var open = false, label = '';
if (!closed) {
if (day === 0 || day === 6) {
open = mins >= 660 && mins < 1260; // 11:00-21:00
} else {
open = (mins >= 660 && mins < 900) || (mins >= 1050 && mins < 1320);
}
}
if (closed) { label = '本日は定休日です';}
else if (open) { label = '営業中 ' + pad(now.getHours()) + ':' + pad(now.getMinutes()) + ' 現在';}
else { label = '営業時間外です';}
text.textContent = label;
badge.classList.toggle('ramen-closed',!open);
}
update();
setInterval(update, 60000);
})();

// ---- メニュータブ ----
(function () {
var tabs = document.querySelectorAll('.ramen-tabs [role="tab"]');
var panels = document.querySelectorAll('.ramen-menu-panel');
tabs.forEach(function (tab) {
tab.addEventListener('click', function () {
tabs.forEach(function (t) { t.setAttribute('aria-selected', 'false');});
tab.setAttribute('aria-selected', 'true');
var key = tab.getAttribute('data-tab');
panels.forEach(function (p) {
p.hidden = p.getAttribute('data-panel')!== key;
});
});
});
})();

// ---- スクロールでふわり ----
(function () {
var els = document.querySelectorAll('.ramen-reveal');
if (!('IntersectionObserver' in window)) {
els.forEach(function (el) { el.classList.add('ramen-in');});
return;
}
var io = new IntersectionObserver(function (entries) {
entries.forEach(function (e) {
if (e.isIntersecting) { e.target.classList.add('ramen-in'); io.unobserve(e.target);}
});
}, { threshold: 0.12});
els.forEach(function (el) { io.observe(el);});
// 保険： 一定時間後に未表示の要素も必ず表示する（環境差で真っ白にならないように）
setTimeout(function () {
els.forEach(function (el) { el.classList.add('ramen-in'); });
}, 2600);
})();

// ---- お問い合わせ（メールアプリ起動） ----
(function () {
var form = document.getElementById('ramen-contactForm');
form.addEventListener('submit', function (ev) {
ev.preventDefault();
var name = form.name.value.trim();
var email = form.email.value.trim();
var type = form.type.value;
var msg = form.message.value.trim();
var err = document.getElementById('ramen-formError');
if (!name || !email || !msg) {
err.textContent = 'お名前・メールアドレス・内容は必須です。すべてご記入ください。';
err.style.display = 'block';
return;
}
err.style.display = 'none';
var subject = '' + type + '｜' + name + ' 様';
var body = 'お名前：' + name + '\nメールアドレス：' + email + '\n種類：' + type + '\n\n' + msg;
window.location.href = 'mailto:info@menya-tamaki.example.jp?subject=' +
encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
document.getElementById('ramen-sentMsg').style.display = 'block';
});
})();

// ---- スクラブヒーロー／モード切り替え ----
(function () {
var wrap = document.getElementById('ramen-scrubWrap');
var scenes = wrap.querySelectorAll('.ramen-scrub-scene');
var caps = wrap.querySelectorAll('.ramen-scrub-cap');
var fill = document.getElementById('ramen-scrubFill');
var count = document.getElementById('ramen-scrubCount');
var hint = document.getElementById('ramen-scrubHint');
var N = scenes.length;
var scrubMode = true;
var ticking = false;

function render() {
ticking = false;
if (view.hidden || !view.classList.contains('scrub-on')) { view.classList.remove('ramen-scrubbing'); return; }
var rect = wrap.getBoundingClientRect();
var total = wrap.offsetHeight - window.innerHeight;
var p = total > 0? Math.min(1, Math.max(0, -rect.top / total)): 0;
var pos = p * (N - 1);
for (var i = 0; i < N; i++) {
var d = Math.abs(pos - i);
scenes[i].style.opacity = Math.max(0, 1 - d).toFixed(3);
var local = Math.min(1, Math.max(0, pos - i + 0.5));
scenes[i].style.transform = 'scale(' + (1.1 - local * 0.1).toFixed(4) + ')';
caps[i].classList.toggle('ramen-on', d < 0.5);
}
fill.style.width = (p * 100).toFixed(1) + '%';
count.textContent = ('0' + (Math.round(pos) + 1)) + ' / 0' + N;
hint.style.opacity = p < 0.02? '1': '0';
// スクラブ中（ステージが画面を覆っている間）はヘッダーを隠す
view.classList.toggle('ramen-scrubbing', rect.top <= 0 && rect.bottom > window.innerHeight);
}
function onScroll() {
if (!ticking) { ticking = true; requestAnimationFrame(render);}
}
render();
})();

        // ---------- ramen: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-ramento]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-ramento"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 14 ---- */
(function(){
try{

(function () {
          var view = document.getElementById("view-curry");
          if (!view) return;
(function () {
"use strict";
/* --- 今日のルー（曜日ローテーション） --- */
var ROUX = {
0:{closed:true, name:"本日お休み", note:"日曜は定休日。明日のルーはバーモントカレー（中辛）です", stamp:"定休日"},
1:{name:"バーモントカレー", note:"中辛 ― りんごとハチミツの、まろやかな月曜日", stamp:"中辛"},
2:{name:"ジャワカレー", note:"中辛 ― キリッと大人味の火曜日。とんかつ相性抜群", stamp:"中辛"},
3:{name:"こくまろカレー", note:"中辛 ― コク深め、水曜日のごほうび", stamp:"中辛"},
4:{name:"ゴールデンカレー", note:"中辛 ― スパイスしっかり、洋食屋の木曜日", stamp:"中辛"},
5:{name:"とろけるカレー", note:"中辛 ― なめらか優しい金曜日。1週間おつかれさま", stamp:"中辛"},
6:{name:"バーモントカレー", note:"土曜は2鍋の日 ― 甘口と中辛、選べます。お子様連れ歓迎", stamp:"甘口・中辛"}
};
var DOW_JA = ["日","月","火","水","木","金","土"];
var lastDateKey = "";
function updateTodayRoux(){
var now = new Date();
var dateKey = now.getFullYear() + "-" + (now.getMonth()+1) + "-" + now.getDate();
if (dateKey === lastDateKey) return;
lastDateKey = dateKey;
var dow = now.getDay();
var today = ROUX[dow];
var dateStr = now.getFullYear() + "年" + (now.getMonth()+1) + "月" + now.getDate() + "日（" + DOW_JA[dow] + "）";
document.getElementById("curry-sbDate").textContent = dateStr;
var rouxDate = document.getElementById("curry-rouxDate");
if (rouxDate) rouxDate.textContent = dateStr;
document.getElementById("curry-sbRoux").textContent = today.name;
document.getElementById("curry-sbNote").textContent = today.note;
document.getElementById("curry-sbStamp").textContent = today.stamp;
view.querySelector(".curry-sb-label").textContent = today.closed ? "看板からのお知らせ" : "今日のルーは";
var rows = view.querySelectorAll("#curry-weekBody tr");
rows.forEach(function(tr){
var isToday = parseInt(tr.getAttribute("data-dow"),10) === dow;
tr.classList.toggle("curry-is-today", isToday);
var nm = tr.querySelector(".curry-roux-name");
if (!nm) return;
var old = nm.querySelector(".curry-today-chip");
if (old) old.remove();
if (isToday) {
var chip = document.createElement("span");
chip.className = "curry-today-chip"; chip.textContent = today.closed ? "今日" : "今日はこれ";
nm.appendChild(chip);
}
});
}
updateTodayRoux();
/* 開きっぱなしでも、日付が変われば看板と今日のルーが勝手に切り替わる */
setInterval(updateTodayRoux, 60000);

/* --- トッピング・シミュレーター --- */
var BASE = 500;
var yenEl = document.getElementById("curry-btYen");
var listEl = document.getElementById("curry-btList");
var buttons = document.getElementById("curry-topGrid").querySelectorAll(".curry-top-btn");
function recalc(){
var total = BASE, picked = [];
buttons.forEach(function(b){
if (b.getAttribute("aria-pressed") === "true") {
total += parseInt(b.getAttribute("data-price"),10);
picked.push(b.getAttribute("data-name"));
}
});
yenEl.textContent = total.toLocaleString("ja-JP");
if (picked.length === 0) {
listEl.textContent = "ライスカレー 500円のみ。トッピングなしも立派な完成形です。";
} else {
listEl.textContent = "ライスカレー 500円 ＋ " + picked.join("、") + "。合計 " + picked.length + "品のトッピングです。";
}
}
buttons.forEach(function(b){
b.addEventListener("click", function(){
var on = b.getAttribute("aria-pressed") === "true";
b.setAttribute("aria-pressed", on? "false": "true");
recalc();
});
});
recalc();

/* --- 物販フィルタ --- */
var fBtns = view.querySelectorAll(".curry-filter-btn");
var goods = document.getElementById("curry-goods").querySelectorAll(".curry-good");
fBtns.forEach(function(fb){
fb.addEventListener("click", function(){
fBtns.forEach(function(x){ x.setAttribute("aria-pressed","false");});
fb.setAttribute("aria-pressed","true");
var f = fb.getAttribute("data-filter");
goods.forEach(function(g){
var show = (f === "all") || (g.getAttribute("data-heat") === f);
g.classList.toggle("curry-is-hidden",!show);
});
});
});

/* --- お問い合わせ（その場で送信） --- */
var form = document.getElementById("curry-contactForm");
form.addEventListener("submit", function(e){
e.preventDefault();
var name = document.getElementById("curry-cfName").value.trim();
var mail = document.getElementById("curry-cfMail").value.trim();
var kind = document.getElementById("curry-cfKind").value;
var msg = document.getElementById("curry-cfMsg").value.trim();
if (!name ||!mail ||!msg) {
document.getElementById("curry-formError").classList.add("curry-show");
return;
}
document.getElementById("curry-formError").classList.remove("curry-show");
var btn = form.querySelector('button[type="submit"]');
if (btn) btn.disabled = true;
fetch("https://dx-taro.web.app/api/v1/public/site-contact", {
method: "POST",
headers: { "Content-Type": "application/json" },
body: JSON.stringify({ source: "curry", name: name, email: mail,
message: "【お母さんのライスカレーへのお問い合わせ】\n種類：" + kind + "\n\n" + msg, website: "" })
}).then(function(res){
if (!res.ok) throw new Error("send failed");
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ event: "generate_lead", contact_source: "base-curry" });
form.reset();
document.getElementById("curry-formDone").classList.add("curry-show");
}).catch(function(){
var err = document.getElementById("curry-formError");
err.textContent = "送信に失敗しました。時間をおいてもう一度お試しください。";
err.classList.add("curry-show");
}).then(function(){ if (btn) btn.disabled = false; });
});

/* --- スクラブヒーロー（スクラブ版のときだけ動く） --- */
var CAPS = [
{t:"まず、大きな鍋でコトコト。", s:"じゃがいも・にんじん・玉ねぎ・お肉。具は普通の大きさで、弱火でゆっくり煮込みます。"},
{t:"ルーは、市販品を堂々と。", s:"火を止めて、今日のルーを割り入れて溶かします。作り方は箱の裏通り。隠し味は、ありません。"},
{t:"ごはんに、たっぷりかけて。", s:"炊きたてのごはんに、お玉からとろり。ルー多めが、お母さんの流儀です。"},
{t:"揚げたて、のせます。", s:"みちこお母さんのとんかつは、注文を受けてから揚げます。サクッという音まで、ごちそうです。"},
{t:"できあがり。", s:"カツはトッピング。うちの看板は、ワンコインの普通のカレーです。"}
];
var track = document.getElementById("curry-scrubTrack");
var frames = track.querySelectorAll(".curry-scrub-frame");
var dots = document.getElementById("curry-scrubDots").querySelectorAll("i");
var swapEl = document.getElementById("curry-scrubSwap");
var stepEl = document.getElementById("curry-scrubStep");
var capTitleEl = document.getElementById("curry-scrubCapTitle");
var capTextEl = document.getElementById("curry-scrubCapText");
var uiEl = document.getElementById("curry-scrubUi");
var hintEl = document.getElementById("curry-scrubHint");
var finalEl = document.getElementById("curry-scrubFinal");
var capIdx = -1;
var swapTimer = null;

function setCaption(i){
if (i === capIdx) return;
capIdx = i;
dots.forEach(function(d, j){ d.classList.toggle("curry-on", j === i); });
swapEl.classList.add("curry-swap");
if (swapTimer) clearTimeout(swapTimer);
swapTimer = setTimeout(function(){
stepEl.textContent = "STEP " + (i + 1) + " / " + CAPS.length;
capTitleEl.textContent = CAPS[i].t;
capTextEl.textContent = CAPS[i].s;
swapEl.classList.remove("curry-swap");
}, 180);
}

function scrubUpdate(){
if (view.hidden || !view.classList.contains("scrub-on")) {
view.classList.remove("curry-is-scrubbing");
return;
}
var vh = window.innerHeight;
var rect = track.getBoundingClientRect();
var total = track.offsetHeight - vh;
var scrolled = Math.min(Math.max(-rect.top, 0), Math.max(total, 0));
var p = total > 0 ? scrolled / total : 0;
var n = frames.length;
var pos = p * (n - 1);
frames.forEach(function(f, i){
var d = Math.abs(pos - i);
var o = Math.max(0, 1 - d);
f.style.opacity = o.toFixed(3);
var sc = 1 + 0.05 * (1 - Math.min(d, 1));
f.style.transform = "scale(" + sc.toFixed(4) + ")";
});
setCaption(Math.round(pos));
var isFinal = p > 0.965;
finalEl.classList.toggle("curry-show", isFinal);
uiEl.style.opacity = isFinal ? "0" : "1";
uiEl.style.pointerEvents = isFinal ? "none" : "auto";
hintEl.style.opacity = isFinal ? "0" : "1";
var active = rect.top < 0 && rect.bottom > vh;
view.classList.toggle("curry-is-scrubbing", active);
}

var ticking = false;
function onScroll(){
if (!ticking) {
ticking = true;
window.requestAnimationFrame(function(){ scrubUpdate(); ticking = false; });
}
}
window.addEventListener("scroll", onScroll, { passive: true });
window.addEventListener("resize", onScroll);
window.addEventListener("hashchange", onScroll);
var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
if (!reduceMotion) scrubUpdate();

/* --- ふわっと出現（往復するたび） --- */
(function(){
if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
var els = Array.prototype.slice.call(view.querySelectorAll(".curry-reveal"));
if (!els.length) return;
els.forEach(function(el){ el.classList.add("rv"); });
function reveal(el,n){
  el.style.transitionDelay = (Math.min(n||0,7)*110) + "ms";
  el.classList.add("in");
  setTimeout(function(){ el.style.transitionDelay = "0ms"; }, 1900);
}
function reset(el){
  el.style.transition = "none"; el.style.transitionDelay = "0ms";
  el.classList.remove("in"); void el.offsetHeight; el.style.transition = "";
}
function sweep(){
  if (view.hidden) return;
  var top = view.querySelector('[data-gpage="top"]');
  if (top && top.hidden) return;
  var limit = window.innerHeight * 0.84, n = 0;
  els.forEach(function(el){
    var r = el.getBoundingClientRect();
    if (r.bottom < -60 || r.top > window.innerHeight + 60) {
      if (el.classList.contains("in")) reset(el);
    } else if (r.top < limit && r.bottom > 0 && !el.classList.contains("in")) {
      reveal(el, n++);
    }
  });
}
var lastSweep = 0, sweepTimer = null;
function queue(){
  var now = Date.now();
  if (now - lastSweep >= 50) { lastSweep = now; sweep(); }
  else if (!sweepTimer) sweepTimer = setTimeout(function(){ sweepTimer = null; lastSweep = Date.now(); sweep(); }, 60);
}
window.addEventListener("scroll", queue, { passive: true });
window.addEventListener("resize", queue);
window.addEventListener("hashchange", queue);
if ("IntersectionObserver" in window) {
  var io = new IntersectionObserver(function(es){
    var n = 0;
    es.forEach(function(e){
      var r = e.target.getBoundingClientRect();
      if (e.isIntersecting && r.bottom > 0 && r.top < window.innerHeight * 0.84 && !e.target.classList.contains("in")) reveal(e.target, n++);
    });
  }, { threshold: 0, rootMargin: "0px 0px -16% 0px" });
  els.forEach(function(el){ io.observe(el); });
}
setInterval(queue, 500);
requestAnimationFrame(function(){ requestAnimationFrame(sweep); });
})();
})();

        // ---------- curry: 元デモのページ内アンカーをスクロールで再現 ----------
        Array.prototype.forEach.call(view.querySelectorAll("[data-curryto]"), function (a) {
          a.addEventListener("click", function (ev) {
            var t = document.getElementById(a.getAttribute("data-curryto"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: "smooth", block: "start" }); }
          });
        });
        })();
      
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 15 ---- */
(function(){
try{

      (function () {
        var view = document.getElementById("view-misekata");
        if (!view) return;
        var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        if (!reduced && "IntersectionObserver" in window) {
          view.classList.add("ms-anim");
          var io = new IntersectionObserver(function (es) {
            es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
          }, { threshold: 0.12 });
          view.querySelectorAll(".ms-reveal").forEach(function (el) { io.observe(el); });
        }
        view.querySelectorAll("[data-ms-scroll]").forEach(function (a) {
          a.addEventListener("click", function (ev) {
            var t = view.querySelector("#" + a.getAttribute("data-ms-scroll"));
            if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: reduced ? "auto" : "smooth" }); }
          });
        });
        var slides = view.querySelectorAll("[data-ms-slide] .ms-s");
        if (!reduced && slides.length > 1) {
          var si = 1;
          setInterval(function () {
            if (view.hidden) return;
            slides[si].classList.remove("on");
            si = (si + 1) % slides.length;
            slides[si].classList.add("on");
          }, 2200);
        }
        var hs = view.querySelector("[data-ms-hscrub]");
        if (hs) {
          var track = hs.querySelector(".ms-track"), bar = hs.querySelector(".ms-bar i");
          var hmove = function () {
            if (view.hidden) return;
            var r = hs.getBoundingClientRect(), vh = window.innerHeight;
            var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
            var max = Math.max(0, track.scrollWidth - hs.clientWidth + 40);
            track.style.transform = "translate(" + (-max * p) + "px,-50%)";
            bar.style.width = (p * 100) + "%";
          };
          window.addEventListener("scroll", hmove, { passive: true });
          hmove();
        }
      })();
    
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 16 ---- */
(function(){
try{

      (function () {
        "use strict";
        /* JS描画Baseの一部（estate/usedcar/bankin/tuning/bicycle/yaoya/ramen/sushi/soba）は
           元デモの閉じタグ不足で後続Baseが前Baseの中に入れ子になっている。
           そのままだと親Baseがhiddenの間は開いても見えないので、
           ルーターが動く前に全Baseを兄弟レベルへ移して正規化する。
           各Baseのサブページは入れ子の外側に残る形で並んでいるため、
           sectionだけを移せば各Baseの中身はそのまま揃う。 */
        (function normalizeBaseViews() {
          var secs = Array.prototype.slice.call(document.querySelectorAll("section.base-view"));
          var anchor = null;
          secs.forEach(function (sec) { if (sec.parentElement === document.body) anchor = sec; });
          secs.forEach(function (sec) {
            if (sec.parentElement !== document.body && anchor) {
              anchor.parentNode.insertBefore(sec, anchor.nextSibling);
              anchor = sec;
            }
          });
        })();
        var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        var META = {
          index: {
            title: "業種別ホームページ見本36件｜カフェ・美容室・旅館・会社…AIでそのまま作れます【DX-taro】",
            desc: "カフェ、美容室、旅館、クリニック、製造業など業種別の完成見本サイト36件。気に入った見本を出発点に、AIコンシェルジュに話すだけで自分のお店の形に変えられます。ゼロから自由に作ることも可能です。",
            img: "https://dx-taro.com/base/assets/7862a49e9d002099.jpg"
          },
          festival: {
            title: "PLASMA FESTIVAL 2027｜音楽フェス公式サイト — Base見本（イベント・フェス）",
            desc: "東京ベイサイドで開催される電子音楽フェス「PLASMA FESTIVAL 2027」の公式サイト型Base。出演アーティスト48組、3ステージ、チケット料金（2日通し ¥25,800〜）とアクセス情報を掲載した、イベント・フェス向け見本サイトです。契約・購入方法、チケット申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/7862a49e9d002099.jpg"
          },
          salon: {
            title: "LUMIÈRE（ルミエール）｜青山のヘアサロン — Base見本（美容室）",
            desc: "席数6席のプライベートヘアサロン「LUMIÈRE」のBase見本。コンセプト、メニュー・料金（カット ¥6,600〜）、スタイリスト、ギャラリー、予約、店舗情報を1ページに集約した美容室向けサイトです。契約・ご利用案内、予約申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/933e34151ca642cf.jpg"
          },
          esthe: {
            title: "Clair（クレール）｜完全個室のエステサロン — Base見本（エステ）",
            desc: "完全個室・女性専用のエステサロン「Clair」のBase見本。フェイシャル、ボディトリートメント、痩身、脱毛のコース詳細と料金（初回 ¥5,500〜）、施術の流れ、よくある質問、体験予約、アクセスを掲載した、エステサロン向けの厚い構成のサイトです。契約について（クーリング・オフ・中途解約）、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/aaf5ab2309a5178b.webp"
          },
          cafe: {
            title: "ひだまり珈琲｜路地の奥の、小さな焙煎カフェ — Base見本（カフェ）",
            desc: "自家焙煎の豆をハンドドリップで淹れる小さなカフェ「ひだまり珈琲」のBase見本。看板メニューのパンケーキ（¥1,280）、タブで切り替わるメニュー、ギャラリー、お知らせ、アクセスを1ページに収めたカフェ・飲食店向けサイトです。ご注文・契約方法、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/edf4f151ead513f4.jpg"
          },
          company: {
            title: "株式会社あおい製作所｜精密加工 — Base見本（企業・製造業）",
            desc: "精密部品加工の「株式会社あおい製作所」のBase見本。事業内容（精密部品加工／金型・治具製作／組立・検査）、強み、お知らせ、会社概要を掲載した、製造業・BtoB企業向けコーポレートサイトです。製品ページ、契約・発注方法、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記まで備えた構成です。",
            img: "https://dx-taro.com/base/assets/924b13a404af8a9f.jpg"
          },
          dxtaro: {
            title: "DX-taro｜業務のDX化を、AIで加速させる — Base見本（サービス紹介LP）",
            desc: "DX-taroのサービス紹介LP型Base。お使いのAIをつなぐAGNOSTIC AIの窓口で、見積・請求、メール、サイト構築まで。製品ラインナップと料金を掲載したLPの見本です。製品ページ、契約方法、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています.",
            img: "https://dx-taro.com/base/assets/2d255680df8ac5ba.webp"
          },
          marche: {
            title: "そらいろマルシェ｜毎月第3日曜の小さな市場 — Base見本（マルシェ・イベント）",
            desc: "毎月第3日曜日、みどりの丘公園に約40店が集まる「そらいろマルシェ」のBase見本。開催情報、出店者紹介（朝採れトマト ¥300、丘のあんバター ¥380など）、マルシェの1日の流れ、アクセスと出店募集を掲載した、マルシェ・市場イベント向けサイトです。出店・参加について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/635f1a2e6e43dad9.jpg"
          },
          clinic: {
            title: "ひかりクリニック｜内科・小児科・皮膚科 — Base見本（クリニック）",
            desc: "地域のかかりつけ医「ひかりクリニック」のBase見本。診療案内（内科・小児科・皮膚科・予防接種・健診）、院長あいさつ、診療時間、当院の特徴（WEB予約・発熱外来の動線分離・院内処方）、クリニック概要・アクセスを掲載した、クリニック・医院向けサイトです。予約・受診案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/ca89d8da182b44f6.jpg"
          },
          ryokan: {
            title: "料亭旅館 月待庵｜源泉かけ流しと懐石の宿 — Base見本（旅館）",
            desc: "信州・月待温泉の全八室の料亭旅館「月待庵」のBase見本。料亭「月待」の月替わり懐石（¥16,500）、お部屋（特別室「朧月」¥52,800〜）、源泉かけ流しの温泉、宿泊プラン・料金、概要・アクセスを掲載した、旅館・温泉宿向けサイトです。ご予約について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/be58ab5707102cb9.jpg"
          },
          ryotei: {
            title: "料亭 松廼家｜金沢・主計町の会席料理 — Base見本（料亭）",
            desc: "明治三十八年創業、金沢・主計町の料亭「松廼家」のBase見本。夜会席のコース（松 ¥19,800／竹 ¥14,300／梅 ¥11,000）、師走の品々、庭に面した個室（松の間・竹の間・梅の間）、ご宴席、店舗情報を掲載した、料亭・会席向けサイトです。ご予約について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/2dd1b00a9c8d3b18.jpg"
          },
          french: {
            title: "メゾン・オベール｜南青山のフレンチレストラン — Base見本（フレンチ）",
            desc: "南青山の全18席のフレンチレストラン「メゾン・オベール」のBase見本。月替わりコース（ランチ ¥6,800／ディナー ¥16,500／プレステージ ¥24,000）、シェフ大場恒一の紹介、3つの約束、店舗情報を掲載した、フレンチ・レストラン向けサイトです。ご予約について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/aac24fc02ef75bf1.jpg"
          },
          diner: {
            title: "SUNNY SIDE DINER｜1957年創業のアメリカンダイナー — Base見本（ダイナー）",
            desc: "下北沢のアメリカンダイナー「SUNNY SIDE DINER」のBase見本。人気メニュー（ダブルチーズバーガー ¥1,780、パンケーキ ¥1,180、シェイク ¥780）、店内の見どころ（1959年製ジュークボックス等）、創業からのストーリー、営業時間・アクセスを掲載した、ダイナー・飲食店向けサイトです。ご予約・貸切について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/dd8aea87b89e030c.jpg"
          },
          verde: {
            title: "トラットリア・ヴェルデ｜薪窯ピッツァと手打ちパスタ — Base見本（イタリアン）",
            desc: "三軒茶屋のイタリアン「トラットリア・ヴェルデ」のBase見本。看板料理（マルゲリータ D.O.C ¥1,680、ポモドーロ ¥1,380）、コース（ヴェルデコース ¥4,800／おまかせ ¥6,800）、こだわり、店舗情報を掲載した、イタリアン・ピッツェリア向けサイトです。ご予約・コースについて、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/70dfcd984b2afb98.jpg"
          },
          homura: {
            title: "炭火酒場 ほむら｜備長炭の串焼きと旬魚 — Base見本（居酒屋）",
            desc: "新宿三丁目の居酒屋「炭火酒場 ほむら」のBase見本。今夜のおすすめ（ねぎま ¥280、本鮪と旬魚の盛り合わせ ¥1,580）、コース・宴会（灯 ¥4,500／焔 ¥6,000／炭 ¥8,000）、店内・お席、店舗情報を掲載した、居酒屋・炭火焼き向けサイトです。ご予約・宴会について、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/2537d1f2cea617c2.jpg"
          },
          luce: {
            title: "オステリア・ルーチェ｜手打ちパスタと薪窯ピッツァ — Base見本（イタリアン）",
            desc: "等々力のイタリアン「オステリア・ルーチェ」のBase見本。看板メニュー（タリアテッレ・ボロネーゼ ¥1,680、マルゲリータ D.O.C ¥1,780）、コース（ランチ ¥2,800／ルーチェコース ¥5,500／おまかせ ¥8,500）、こだわり、店舗情報を掲載した、イタリアン・オステリア向けサイトです。ご予約・パーティーについて、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/90334180e36213bd.jpg"
          },
          dayservice: {
            title: "デイサービス ひだまりの家｜柏市の通所介護 — Base見本（デイサービス）",
            desc: "千葉県柏市のデイサービス（通所介護）「ひだまりの家」のBase見本。定員18名の小規模施設で、機能訓練・レクリエーション・手作り昼食・入浴・送迎のサービス紹介、1日の流れ、料金表（要介護1で1日 約1,348円〜・1割負担の目安）、施設概要を掲載した、デイサービス・介護事業所向けサイトです。見学・ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/ad3b564fc5ba4d85.jpg"
          },
          carehome: {
            title: "ケアホーム あおぞら苑｜特別養護老人ホーム・デイサービス — Base見本（老人ホーム）",
            desc: "特別養護老人ホーム（定員60名・全室個室ユニット型）とデイサービスセンター（定員35名）を併設した「ケアホーム あおぞら苑」のBase見本。2つのサービス、3つの約束、自園調理のお食事、施設概要、入居までの流れを掲載した、老人ホーム・介護施設向けサイトです。入居・ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/c5a4fe35aec4a7b3.jpg"
          },
          transport: {
            title: "あおぞらエクスプレス株式会社｜総合物流・運送 — Base見本（運送会社）",
            desc: "総合物流・運送会社「あおぞらエクスプレス」のBase見本。チャーター・幹線・冷蔵冷凍・倉庫保管など6つのサービス、距離制運賃表（2t車 〜100km ¥36,000〜・税別）、全国9拠点・保有車両312台のネットワーク、安全・品質への取り組み、会社概要を掲載した、運送会社・物流向けコーポレートサイトです。お見積もりの流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/4e0b02b870519293.jpg"
          },
          grouphome: {
            title: "グループホーム さくら庵｜認知症対応型・定員18名（2ユニット） — Base見本（グループホーム）",
            desc: "さいたま市桜区の認知症対応型グループホーム「さくら庵」のBase見本。定員18名（9名×2ユニット）・全室個室、木造2階建て・延床618㎡でエレベーター完備の施設と、ユニットごとの家庭的な暮らし、施設・お部屋、一日の流れ、料金の目安（月額 約17万円）、入居の流れを掲載した、グループホーム・介護施設向けサイトです。申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/f33a4eacec6039ac.jpg"
          },
          dental: {
            title: "さくら歯科クリニック｜家族みんなのかかりつけ歯科 — Base見本（歯科医院）",
            desc: "地域密着の歯科医院「さくら歯科クリニック」のBase見本。診療案内（一般歯科・小児歯科・予防歯科・矯正・インプラント・審美）、自費診療の料金表（エアフロー ¥11,000、インプラント ¥440,000〜など）、選ばれる理由、院長あいさつ、医院概要・アクセスを掲載した、歯科医院向けサイトです。初めての方へ（初診の流れ）、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/b8a6217f6b24be46.jpg"
          },
          market: {
            title: "まるごと市場 ひだまり｜毎日が、オープン。今日の特売・クーポン — Base見本（スーパー）",
            desc: "スーパーマーケット「まるごと市場 ひだまり」のBase見本。本日の特売（完熟トマト ¥98、白菜 ¥88、国産牛切り落とし 100g ¥198など）、部門ごとの「本日の〜」、今日のクーポン（お会計5%OFFほか）、プッシュ通知の案内、そして開店前に売り場を撮ってAIに渡すだけの「毎日の作り方」までを掲載した、スーパー・食品小売向けの毎日更新型サイトです。クーポン・お知らせ通知、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/e65354f5069e825c.jpg"
          },
          roadside: {
            title: "道の駅 もみじ谷｜毎日が新鮮、山あいの直売所・レストラン・足湯 — Base見本（道の駅）",
            desc: "山梨県北杜市の山あい、標高およそ900mの谷あいに建つ道の駅「もみじ谷」のBase見本。グレーの瓦屋根が連なる大屋根の木造駅舎に、生産者62軒の直売所、レストラン「谷の台所」、ベーカリー、足湯。今朝の入荷は曜日で自動で変わり、営業状況は日付から判定。駅の一日をめくるスクラブヒーロー付き。施設案内・直売所・お食事・特産品・イベント・アクセス・お問い合わせの9ページ構成です。体験・発送のご案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/e8e1ef38e2bee9c5.jpg"
          },
          estate: {
            title: "すまいる不動産｜大宮の賃貸・売買・売却査定 — Base見本（不動産会社）",
            desc: "さいたま市大宮区の不動産会社「すまいる不動産」のBase見本。大宮駅西口から徒歩3分、地域密着・創業18年。賃貸・売買の物件検索（エリア・駅・価格・間取り・キーワード）、条件絞り込み、間取り図つきの物件詳細ページがそのまま動く物件データベース型。内観写真はすべて荷物のない空室で統一。売却の無料査定、お客様の声、会社概要も掲載。ご相談・内見の流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/895c6bdcd6fbfcc9.jpg"
          },
          usedcar: {
            title: "ドライブ工房｜高崎の中古車販売・買取・車検 — Base見本（中古車販売店）",
            desc: "群馬県高崎市の中古車販売店「オートガレージ ドライブ工房」のBase見本。創業2000年・高崎で25年。展示場から納車までをめくるスクラブヒーロー、カテゴリ絞り込みつきの在庫一覧（全86台から掲載）、修復歴まで開示する車両詳細ページ、実質年率3.9%のローンシミュレーションがそのまま動きます。買取査定は無料・約30分で査定額は3日間保証、車検は自社工場対応・代車無料、保証プランはあんしん1年¥33,000から。購入・買取の流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/68fd364674986f4f.jpg"
          },
          bankin: {
            title: "鈑金工房 玄火｜川口の板金塗装・フレーム修正 — Base見本（板金塗装）",
            desc: "埼玉県川口市の板金塗装工場「鈑金工房 玄火」のBase見本。創業1987年・38年、累計施工24,800台、在籍職人7名。溶接・フレーム修正・磨き・塗装ブースと修理の工程をめくるスクラブヒーロー、ドラッグで比較できるビフォーアフター事例（ドア大凹み 板金＋部分塗装 ¥86,000・工期4日など）、料金の目安（小キズ・小さなヘコミ ¥16,500〜、ドア1枚 板金＋塗装 ¥55,000〜、全塗装 ¥440,000〜、フレーム修正 ¥110,000〜、いずれも税別）、職人紹介、写真見積もりフォーム（当日〜翌営業日に概算返信・無料、代車無料）を掲載。修理の流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/f7be0b55b122eadb.jpg"
          },
          tuning: {
            title: "GARAGE APEX｜千葉のチューニング・ECUセッティング — Base見本（チューニングショップ）",
            desc: "千葉市中央区のチューニングショップ「GARAGE APEX」のBase見本。創業18年、累計施工1,240台超。デモカーGRスープラは847PS実測・袖ヶ浦フォレストレースウェイ1分58秒4。エンジン製作・手作業・足回り・サーキット・ECUと、仕上がる過程を6シーンでめくるスクラブヒーロー、実測値で語る施工事例（RX-8 342PS、GR86への2JZスワップ 618PS・公認取得済）、カテゴリで絞り込めるパーツ販売、料金の目安（シャシダイ測定 ¥11,000〜、ECU現車合わせ ¥88,000〜、いずれも税込）、走行会の案内を掲載。作業の流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/5f8ec55f9bb303de.jpg"
          },
          bicycle: {
            title: "ペダル工房 SETAGAYA｜三軒茶屋の自転車販売・修理 — Base見本（自転車店）",
            desc: "東京都世田谷区・三軒茶屋駅から徒歩4分の自転車店「ペダル工房 SETAGAYA」のBase見本。2012年創業の小さな工房。店先・整備の手元・パーツ・仕上がりと、場面をめくるスクラブヒーロー、カテゴリで絞り込める取扱い自転車（エアロロード R9 ¥248,000、TOKYO CRUISER ¥89,800、デイリー e ¥138,800など・税込）、修理料金表（パンク修理 ¥1,100〜で当日お渡し、安全点検 ¥2,200、オーバーホール ¥16,500〜）、カスタム・オーダーの案内を掲載。他店で買った自転車の修理も歓迎です。ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/268bc3835b5d455b.jpg"
          },
          yaoya: {
            title: "八百屋 まる八｜阿佐谷の商店街・三代続く青果店 — Base見本（八百屋）",
            desc: "東京都杉並区・阿佐谷パールセンター商店街の八百屋「まる八」のBase見本。創業1968年、三代目店主が毎朝5時に市場で目利きする青果店。仕入れから店先に並ぶまで、朝の流れをめくるスクラブヒーロー、日付で自動で変わる「今朝の仕入れ」、本日の特売（完熟トマト ¥298、春キャベツ ¥178、いちご「とちあいか」¥498、葉付き大根 ¥150・いずれも税込）、野菜と果物の品揃え、店主の目利き、配達の案内（お買い上げ ¥2,000以上で配達料無料）を掲載。ご利用・配達の案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/3bd6b0a02062d0c6.jpg"
          },
          ramen: {
            title: "麺屋 たまき｜中野の自家製麺らぁ麺 — Base見本（ラーメン店）",
            desc: "中野駅北口から徒歩4分、夫婦ふたりで営むカウンター9席のらぁ麺店「麺屋 たまき」のBase見本。十八時間炊く濃厚スープ、毎朝打つ自家製麺、備長炭で炙る吊るし焼きチャーシュー。メニュー（特製醤油らぁ麺 ¥1,150〜）はタブ切り替え、営業中バッジは時刻で自動判定、ヒーローは一杯ができるまでのスクラブ演出。ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/67b8250b47b1201c.png"
          },
          sushi: {
            title: "鮨 魚辰｜葛飾・立石のカウンター鮨 — Base見本（寿司店）",
            desc: "東京都葛飾区・京成立石駅から徒歩4分の寿司店「鮨 魚辰」のBase見本。創業二十年、二代目が握るカウンター8席の鮨処。本まぐろの艶・大将の手元・茹でたての湯気と、シズル感のある6シーンをめくるスクラブヒーロー、毎朝の豊洲仕入れがそのまま載る「本日の魚」、おまかせコース（梅 ¥6,000／竹 ¥8,500／特上「松」¥12,000・税込）、タブ切り替えのお品書き、ランチ（¥1,200〜）、予約フォームを掲載。ご予約の案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/35bb453950f51e5c.jpg"
          },
          soba: {
            title: "手打ちそば 玄庵｜松本の二八・石臼挽き — Base見本（そば店）",
            desc: "長野県松本市の手打ちそば処「玄庵（げんあん）」のBase見本。創業平成三年。信州産そば粉を店内の石臼で挽き、毎朝二八で打つ手打ちそば。朝の仕込み・麺の艶・揚げたての天ぷら・湯気と、シズル感のある6シーンをめくるスクラブヒーロー、日付が自動表示される本日のおすすめ、タブ切り替えのお品書き（せいろ ¥850、天ざる膳 ¥1,650、鴨せいろ ¥1,450・税込）、季節の限定そば、年越しそばの予約（生そば二人前・つゆ付き ¥1,900）を掲載。売り切れ次第閉店、24席の小さな店です。ご予約・ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/e8d8491c1aa334b5.jpg"
          },
          misekata: {
            title: "ミセカタ制作室｜思いを形に！魅了するサイト、作ります。 — Base見本（サイト制作請負）",
            desc: "サイト制作を請け負う「ミセカタ制作室」のBase見本。業種別サンプルを実際に開ける制作実績として並べ、動画スクラブなど見せる機能、進め方、料金の目安（要相談）まで一枚の長いLPに収めた、副業から始められる制作請負向けサイトです。契約・制作の流れ、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/f825bc8c9a9d068f.jpg"
          },
          raihoken: {
            title: "麺や来訪軒｜湯気の向こうに、旨さがある。 — Base見本（ラーメン店）",
            desc: "カウンター10席の小さならーめん店「麺や来訪軒」のBase見本。毎朝仕込むスープと店で打つ中太麺、湯気の立つ一杯を大きく見せ、本日のおすすめは流れる帯で知らせます。お品書き（来訪軒らーめん 880円、味玉味噌らーめん 980円、チャーシュー麺 1,180円・税込）、こだわり、店内の様子、トッピング・サイド、店舗情報まで一枚に収めた個人店の標準形です。ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/9bf9f2e6ba47373c.webp"
          },
          curry: {
            title: "お母さんのライスカレー｜普通のカレーを、普通に、ワンコイン。巣鴨 — Base見本（カレー専門店）",
            desc: "東京都豊島区・巣鴨のライスカレー専門店「お母さんのライスカレー」のBase見本。市販のルーを箱の裏通りに作る、日替わりワンコイン500円のカレー。曜日で変わる「今日のルー」の木の看板、トッピング・シミュレーター（とんかつ +¥250など）、今日のルーがそのまま買える物販コーナー、アフロ強めの昭和のお母さんスタイルのスタッフ紹介、カレーができるまでをめくるスクラブヒーローを掲載。ご利用案内、申し込み一覧、利用規約・プライバシーポリシー・特定商取引法に基づく表記も備えています。",
            img: "https://dx-taro.com/base/assets/9d8560c63c40a243.webp"
          }
        };
        var SUBTITLES = {
          festival: { contract: "｜契約・購入方法", applications: "｜チケット申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          salon: { contract: "｜契約・ご利用案内", applications: "｜予約申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          esthe: { courses: "｜コース詳細", price: "｜料金案内", flow: "｜施術の流れ", faq: "｜よくある質問", reserve: "｜体験予約", access: "｜アクセス", contract: "｜契約について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          cafe: { contract: "｜ご注文・契約方法", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          company: { products: "｜製品ページ", contract: "｜契約・発注方法", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          dxtaro: { products: "｜製品ページ", contract: "｜契約方法", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          marche: { contract: "｜出店・参加について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          clinic: { contract: "｜予約・受診案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          ryokan: { contract: "｜ご予約について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          ryotei: { contract: "｜ご予約について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          french: { contract: "｜ご予約について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          diner: { contract: "｜ご予約・貸切について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          verde: { contract: "｜ご予約・コースについて", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          homura: { contract: "｜ご予約・宴会について", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          luce: { contract: "｜ご予約・パーティーについて", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          dayservice: { contract: "｜見学・ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          carehome: { contract: "｜入居・ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          transport: { contract: "｜お見積もりの流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          grouphome: { contract: "｜入居の流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          dental: { contract: "｜初めての方へ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          market: { contract: "｜クーポン・お知らせ通知", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          roadside: { contract: "｜体験・発送のご案内", access: "｜アクセス・営業時間", contact: "｜お問い合わせ", events: "｜イベント・体験", facilities: "｜施設案内", food: "｜お食事", goods: "｜特産品・お土産", market: "｜直売所", news: "｜お知らせ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          estate: { contract: "｜ご相談・内見の流れ", buy: "｜売買物件", company: "｜会社概要", contact: "｜お問い合わせ", detail: "｜物件詳細", news: "｜お知らせ", rent: "｜賃貸物件", sell: "｜売却の相談", voices: "｜お客様の声", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          usedcar: { contract: "｜購入・買取の流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          bankin: { contract: "｜修理の流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          tuning: { contract: "｜作業の流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          bicycle: { contract: "｜ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          yaoya: { contract: "｜ご利用・配達の案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          ramen: { contract: "｜ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          sushi: { contract: "｜ご予約の案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          soba: { contract: "｜ご予約・ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
          misekata: { contract: "｜契約・制作の流れ", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
raihoken: { contract: "｜ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" },
                    curry: { contract: "｜ご利用案内", applications: "｜申し込み一覧", terms: "｜利用規約", privacy: "｜プライバシーポリシー", tokushoho: "｜特定商取引法に基づく表記" }
        };
        var descEl = document.querySelector('meta[name="description"]');
        var indexView = document.getElementById("view-index");
        var views = {};
        Object.keys(META).forEach(function (k) {
          if (k !== "index") views[k] = document.getElementById("view-" + k);
        });

        // ---------- 伝える道具の共有状態（編集プレビュー／参照モード） ----------
        var currentBaseKey = "index";
        var editingBase = "cafe";
        var editingName = "ひだまり珈琲";
        var cfRouteReset = null;
        var BASE_NAMES = { festival: "PLASMA FESTIVAL 2027", salon: "LUMIÈRE（ルミエール）", esthe: "Clair（クレール）", cafe: "ひだまり珈琲", company: "株式会社あおい製作所", dxtaro: "DX-taro.", marche: "そらいろマルシェ", clinic: "ひかりクリニック", ryokan: "料亭旅館 月待庵", ryotei: "料亭 松廼家", french: "メゾン・オベール", diner: "SUNNY SIDE DINER", verde: "トラットリア・ヴェルデ", homura: "炭火酒場 ほむら", luce: "オステリア・ルーチェ", dayservice: "デイサービス ひだまりの家", carehome: "ケアホーム あおぞら苑", transport: "あおぞらエクスプレス", grouphome: "グループホーム さくら庵", dental: "さくら歯科クリニック", market: "まるごと市場 ひだまり", roadside: "道の駅 もみじ谷", estate: "すまいる不動産", usedcar: "ドライブ工房", bankin: "鈑金工房 玄火", tuning: "GARAGE APEX", bicycle: "ペダル工房 SETAGAYA", yaoya: "八百屋 まる八", ramen: "麺屋 たまき", sushi: "鮨 魚辰", soba: "手打ちそば 玄庵", curry: "お母さんのライスカレー", misekata: "ミセカタ制作室", raihoken: "麺や来訪軒" };

        var OWN_SLUG = (location.pathname.match(/^\/base\/([a-z]+)\//) || [])[1] || null;
        function route() {
          var hash = location.hash || "#/";
          var m = hash.match(/^#\/base\/([a-z]+)(-scrub)?/);
          if (OWN_SLUG && m && m[1] !== OWN_SLUG && META[m[1]]) {
            var seg = (hash.split("/")[3] || "").replace(/[^a-z]/g, "");
            location.href = "/base/" + m[1] + "/" + (m[2] ? "?scrub=1" : "") +
              (seg ? "#/base/" + m[1] + "/" + seg : "") +
              (location.search.indexOf("embed=1") >= 0 ? (m[2] ? "&embed=1" : "?embed=1") : "");
            return;
          }
          if (OWN_SLUG && !m && (hash === "#/" || hash === "#")) {
            if (location.search.indexOf("embed=1") < 0 && window.__baseRouted) { location.href = "/base/"; return; }
          }
          var key = m && views[m[1]] ? m[1] : (OWN_SLUG && views[OWN_SLUG] ? OWN_SLUG : "index");
          window.__baseRouted = true;
          var PUBLIC_OPEN = { festival:1, salon:1, ryokan:1, cafe:1, company:1, dxtaro:1, marche:1 };
          /* 独立ページ化: そのBaseのページでは常に開く */
          var scrub = !!(((m && m[2]) || /[?&]scrub=1/.test(location.search)) && key !== "index" && key !== "festival" && key !== "dxtaro");
          if (indexView) indexView.hidden = key !== "index";
          Object.keys(views).forEach(function (k) {
            if (views[k]) views[k].hidden = k !== key;
            if (k === key) views[k].classList.toggle("scrub-on", scrub);
          });
          document.title = META[key].title + (scrub ? "（動画スクラブ版）" : "");
          if (descEl) descEl.setAttribute("content", META[key].desc);
          // OGPも表示中のBaseに合わせる（ハッシュURLは個別にインデックスされないため、canonicalは /base/ のまま）
          (function () {
            var setMeta = function (prop, val) {
              var el = document.querySelector('meta[property="' + prop + '"]');
              if (!el) { el = document.createElement("meta"); el.setAttribute("property", prop); document.head.appendChild(el); }
              el.setAttribute("content", val);
            };
            setMeta("og:title", META[key].title);
            setMeta("og:description", META[key].desc);
            setMeta("og:url", key === "index" ? "https://dx-taro.com/base/" : "https://dx-taro.com/base/" + key + "/");
            if (META[key].img) setMeta("og:image", META[key].img);
            setMeta("og:type", "website");
          })();
          if (key !== "index") {
            var sw = views[key].querySelector(".ver-switch");
            if (sw) {
              sw.setAttribute("href", location.search.indexOf("embed=1") >= 0 ? (scrub ? "#/base/" + key : "#/base/" + key + "-scrub") : (scrub ? "./" : "?scrub=1"));
              sw.textContent = scrub ? "通常版で見る" : "動画スクラブ版で見る";
            }
          }
          // 複数ページ構成（全Base共通）：#/base/<key>/<page> で子ページが分かれる
          if (key !== "index") {
            var seg2 = (hash.split("/")[3] || "top").replace(/[^a-z]/g, "");
            var view2 = views[key];
            var pageEls = view2.querySelectorAll(".gpage, .esx-page");
            var page = "top", found2 = false;
            Array.prototype.forEach.call(pageEls, function (pg) {
              var pn = pg.getAttribute("data-gpage") || pg.getAttribute("data-esx-page");
              if (pn === seg2) found2 = true;
            });
            if (found2) page = seg2;
            Array.prototype.forEach.call(pageEls, function (pg) {
              var pn2 = pg.getAttribute("data-gpage") || pg.getAttribute("data-esx-page");
              pg.hidden = pn2 !== page;
            });
            view2.classList.toggle("sub-on", page !== "top");
            view2.classList.toggle("esx-sub", page !== "top");
            Array.prototype.forEach.call(view2.querySelectorAll("[data-gnav], [data-esx-nav]"), function (a) {
              var an = a.getAttribute("data-gnav") || a.getAttribute("data-esx-nav");
              if (an === page) a.setAttribute("aria-current", "page");
              else a.removeAttribute("aria-current");
            });
            var sub2 = (SUBTITLES[key] && SUBTITLES[key][page]) || "";
            document.title = META[key].title + sub2 + (scrub ? "（動画スクラブ版）" : "");
          }
          currentBaseKey = key;
          document.body.classList.toggle("base-open", key !== "index");
          document.body.classList.toggle("ref-mode", key !== "index" && key !== editingBase);
          if (cfRouteReset) cfRouteReset(key);
          window.scrollTo(0, 0);
          updateScrubs();
          // お母さんのライスカレーは常に先頭から開く：描画前に付けたスクラブ確定クラスはルーター側の scrub-on に引き継がれたので外し、カレー表示中だけスクロール復元を切る
          document.documentElement.classList.remove("pre-curry-scrub");
          try { history.scrollRestoration = key === "curry" ? "manual" : "auto"; } catch (e) {}
          if (key === "curry") window.scrollTo(0, 0);
        }
        window.addEventListener("hashchange", route);
        route(); /* 独立ページ化: 後続エンジンで止まっても初期表示を確定させる */

        // ---------- filters ----------
        var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-filter]"));
        var cards = Array.prototype.slice.call(document.querySelectorAll("#cards .card"));
        var note = document.getElementById("count-note");
        chips.forEach(function (chip) {
          chip.addEventListener("click", function (ev) {
            ev.preventDefault();
            var f = chip.getAttribute("data-filter");
            chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
            var shown = 0;
            cards.forEach(function (card) {
              var ok = f === "all" || card.getAttribute("data-cat") === f;
              card.style.display = ok ? "" : "none";
              if (ok) shown++;
            });
            note.textContent = "Base " + shown + "件 — 上から7件は開けます。その下は契約後に開けます";
          });
        });

        // ---------- 詳しくはこちら（下の詳しい説明へスクロール） ----------
        Array.prototype.forEach.call(document.querySelectorAll("[data-scrollto]"), function (btn) {
          btn.addEventListener("click", function () {
            var t = document.getElementById(btn.getAttribute("data-scrollto"));
            if (t) t.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
          });
        });

        // ---------- video scrub engine ----------
        var scrubs = Array.prototype.slice.call(document.querySelectorAll("[data-scrub]"));
        function updateScrubs() {
          if (!scrubs) return;
          scrubs.forEach(function (root) {
            if (root.offsetParent === null) return;
            var rect = root.getBoundingClientRect();
            var total = root.offsetHeight - window.innerHeight;
            if (total <= 0) return;
            var p = -rect.top / total;
            p = Math.max(0, Math.min(1, p));
            var media = root.querySelector("[data-scrub-media]");
            var imgs = root.querySelectorAll(".scrub-img");
            var n = imgs.length;
            var seg = p * (n - 1);
            Array.prototype.forEach.call(imgs, function (img, i) {
              var d = Math.abs(seg - i);
              img.style.opacity = d >= 1 ? "0" : (1 - d).toFixed(3);
              var sc = 1.17 - 0.14 * p;
              img.style.transform = "scale(" + sc.toFixed(3) + ")";
            });
            var caps = root.querySelectorAll("[data-cap]");
            var capP = Math.min(1, p / 0.8);
            var idx = Math.min(caps.length - 1, Math.floor(capP * caps.length));
            Array.prototype.forEach.call(caps, function (c, i) { c.classList.toggle("on", i === idx); });
            var dots = root.querySelectorAll("[data-scrub-dots] i");
            Array.prototype.forEach.call(dots, function (d, i) { d.classList.toggle("on", i === idx); });
            var bar = root.querySelector("[data-scrub-bar]");
            if (bar) bar.style.width = (p * 100).toFixed(1) + "%";
            var hint = root.querySelector("[data-scrub-hint]");
            if (hint) hint.style.opacity = p > 0.04 ? "0" : "1";
            // 最終フレーム＝ヒーロー：語りかけが消え、ヒーロー表示がその場に定着する
            var heroEl = root.querySelector("[data-scrub-hero]");
            if (heroEl) {
              var hp = Math.max(0, Math.min(1, (p - 0.76) / 0.18));
              heroEl.style.opacity = hp.toFixed(3);
              heroEl.style.transform = "translateY(" + ((1 - hp) * 26).toFixed(1) + "px)";
              var capsWrap = root.querySelector(".scrub-caps");
              if (capsWrap) capsWrap.style.opacity = (1 - hp).toFixed(3);
              var dotsWrap = root.querySelector("[data-scrub-dots]");
              if (dotsWrap) dotsWrap.style.opacity = (1 - hp).toFixed(3);
            }
          });
        }
        var scrubTicking = false;
        window.addEventListener("scroll", function () {
          if (!scrubTicking) {
            window.requestAnimationFrame(function () { updateScrubs(); scrubTicking = false; });
            scrubTicking = true;
          }
        }, { passive: true });
        window.addEventListener("resize", updateScrubs);

        // ---------- festival engine (original demo) ----------
        (function festival() {
          var view = document.getElementById("view-festival");
          if (!view) return;
          var railHTML = "";
          for (var i = 0; i < 8; i++) railHTML += "<span>⚠ CAUTION ⚠</span>";
          view.querySelectorAll("[data-rail]").forEach(function (el) { el.innerHTML = railHTML + railHTML; });
          var diag = "";
          for (var j = 0; j < 6; j++) diag += "CAUTION ⚠ PLASMA ⚠ KEEP OUT ⚠ CAUTION ⚠ ";
          view.querySelectorAll("[data-diag]").forEach(function (el) { el.innerHTML = "<span>" + diag + "</span><span>" + diag + "</span>"; });
          var diagBack = "";
          for (var k = 0; k < 6; k++) diagBack += "FEEL THE DROP /// NO SLEEP /// ";
          view.querySelectorAll("[data-diag-back]").forEach(function (el) { el.innerHTML = "<span>" + diagBack + "</span><span>" + diagBack + "</span>"; });
          var mq = "";
          for (var m2 = 0; m2 < 4; m2++) mq += "FEEL THE DROP <i>★</i> PLASMA 2027 <i>★</i> TOKYO BAY <i>★</i> ";
          view.querySelectorAll("[data-marquee]").forEach(function (el) { el.innerHTML = "<span>" + mq + "</span><span>" + mq + "</span>"; });

          var slides = Array.prototype.slice.call(view.querySelectorAll(".fesx-base .slide"));
          var cur = 0;
          if (!reduceMotion && slides.length > 1) {
            setInterval(function () {
              if (view.hidden) return;
              slides[cur].classList.remove("active", "zoom-out");
              cur = (cur + 1) % slides.length;
              slides[cur].classList.add("active");
              if (cur % 2 === 1) slides[cur].classList.add("zoom-out");
            }, 4200);
          }
          var bgSlides = Array.prototype.slice.call(view.querySelectorAll(".fesx-bg .bgs"));
          var bgCur = 0;
          if (!reduceMotion && bgSlides.length > 1) {
            setInterval(function () {
              if (view.hidden) return;
              bgSlides[bgCur].classList.remove("active", "drift-b");
              bgCur = (bgCur + 1) % bgSlides.length;
              bgSlides[bgCur].classList.add("active");
              if (bgCur % 2 === 1) bgSlides[bgCur].classList.add("drift-b");
            }, 4600);
          }
          var popCards = Array.prototype.slice.call(view.querySelectorAll(".fesx-pop"));
          var pool = [
            { src: "/base/assets/be07d9aa820294fc.jpg", tag: "DJ KAIJU NOVA" },
            { src: "/base/assets/08340f58469aa8d5.jpg", tag: "THE CROWD" },
            { src: "/base/assets/8373c7bbeba76010.jpg", tag: "DJ VOLTEX" },
            { src: "/base/assets/c2e9af6fc7df14c7.jpg", tag: "MAIN STAGE" },
            { src: "/base/assets/9cde2f2b046372c7.jpg", tag: "FIREWORKS" },
            { src: "/base/assets/eb81e57f80d6c320.jpg", tag: "DJ NEON SAMURAI" },
            { src: "/base/assets/844c3623ff67e129.jpg", tag: "LASER SHOW" },
            { src: "/base/assets/7862a49e9d002099.jpg", tag: "60,000 PEOPLE" }
          ];
          popCards.forEach(function (card, idx) {
            setTimeout(function () { card.classList.add("in"); }, reduceMotion ? 0 : 200 + idx * 220);
          });
          if (!reduceMotion) {
            var poolIdx = 4;
            setInterval(function () {
              if (view.hidden) return;
              var visible = popCards.filter(function (c) { return c.offsetParent !== null; });
              if (!visible.length) return;
              var card = visible[Math.floor(Math.random() * visible.length)];
              var item = pool[poolIdx % pool.length]; poolIdx++;
              card.classList.remove("swap"); void card.offsetWidth;
              var img = card.querySelector("img");
              setTimeout(function () { img.src = item.src; card.setAttribute("data-tag", item.tag); }, 160);
              card.classList.add("swap");
            }, 2900);
          }
          var target = new Date("2027-09-18T12:00:00+09:00").getTime();
          function pad(n) { return (n < 10 ? "0" : "") + n; }
          function tick() {
            var diff = Math.max(0, target - Date.now());
            var dEl = document.getElementById("cd-d");
            if (!dEl) return;
            document.getElementById("cd-d").textContent = Math.floor(diff / 86400000);
            document.getElementById("cd-h").textContent = pad(Math.floor(diff % 86400000 / 3600000));
            document.getElementById("cd-m").textContent = pad(Math.floor(diff % 3600000 / 60000));
            document.getElementById("cd-s").textContent = pad(Math.floor(diff % 60000 / 1000));
          }
          tick(); setInterval(tick, 1000);

          view.querySelectorAll("[data-fesscroll]").forEach(function (btn) {
            btn.addEventListener("click", function () {
              var t = document.getElementById(btn.getAttribute("data-fesscroll"));
              if (t) t.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
            });
          });
          var revealEls = view.querySelectorAll(".fesx-reveal");
          if ("IntersectionObserver" in window) {
            var io = new IntersectionObserver(function (entries) {
              entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("on"); io.unobserve(e.target); } });
            }, { threshold: 0.08, rootMargin: "0px 0px 12% 0px" });
            revealEls.forEach(function (el) { io.observe(el); });
          } else {
            revealEls.forEach(function (el) { el.classList.add("on"); });
          }
          setInterval(function () {
            if (!view.hidden) revealEls.forEach(function (el) {
              var r = el.getBoundingClientRect();
              if (r.top < window.innerHeight * 1.05) el.classList.add("on");
            });
          }, 2500);
        })();

        // ---------- salon hero crossfade ----------
        (function salon() {
          var view = document.getElementById("view-salon");
          if (!view) return;
          var slides = view.querySelectorAll(".slx-slide");
          var idx = 0;
          if (slides.length > 1 && !reduceMotion) {
            setInterval(function () {
              if (view.hidden) return;
              slides[idx].classList.remove("active");
              idx = (idx + 1) % slides.length;
              slides[idx].classList.add("active");
            }, 6500);
          }
          var form = document.getElementById("salonReserveForm");
          if (form) {
            var dateInput = document.getElementById("sl-fDate");
            if (dateInput) dateInput.min = new Date().toISOString().split("T")[0];
            form.addEventListener("submit", function (ev) {
              ev.preventDefault();
              var name = document.getElementById("sl-fName").value.trim();
              var tel = document.getElementById("sl-fTel").value.trim();
              var date = dateInput.value;
              var time = document.getElementById("sl-fTime").value;
              var menu = document.getElementById("sl-fMenu").value;
              var stylist = document.getElementById("sl-fStylist").value;
              var note2 = document.getElementById("sl-fNote").value.trim();
              if (!name || !date || !menu) return;
              var lines = [
                "LUMIÈRE ご予約希望",
                "──────────────",
                "お名前：" + name,
                "お電話番号：" + (tel || "（未入力）"),
                "ご希望日時：" + date + " " + time,
                "メニュー：" + menu,
                "担当スタイリスト：" + stylist,
                "ご要望：" + (note2 || "（なし）")
              ];
              var subject = encodeURIComponent("" + name + "様 " + date + " " + time);
              var body = encodeURIComponent(lines.join("\n"));
              var mailLink = document.createElement("a");
              mailLink.href = "mailto:reserve@lumiere-salon.example.jp?subject=" + subject + "&body=" + body;
              document.body.appendChild(mailLink);
              mailLink.click();
              mailLink.remove();
            });
          }
        })();

        // ---------- esthe reservation confirm ----------
        (function esthe() {
          var form = document.getElementById("estheReserveForm");
          if (!form) return;
          form.addEventListener("submit", function (ev) {
            ev.preventDefault();
            var items = [
              ["お名前", document.getElementById("es-fName").value.trim()],
              ["お電話番号", document.getElementById("es-fTel").value.trim()],
              ["メールアドレス", document.getElementById("es-fMail").value.trim() || "（未入力）"],
              ["ご希望のコース", document.getElementById("es-fCourse").value],
              ["第1希望", (document.getElementById("es-fDate1").value || "未指定") + " " + document.getElementById("es-fTime1").value],
              ["第2希望", (document.getElementById("es-fDate2").value || "未指定") + " " + document.getElementById("es-fTime2").value],
              ["お悩み・ご質問", document.getElementById("es-fNote").value.trim() || "（なし）"]
            ];
            var list = document.getElementById("estheConfirmList");
            list.innerHTML = "";
            items.forEach(function (it) {
              var li = document.createElement("li");
              li.textContent = it[0] + "：" + it[1];
              list.appendChild(li);
            });
            var box = document.getElementById("estheConfirm");
            box.hidden = false;
            box.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
          });
        })();

        // ---------- cafe menu tabs ----------
        (function cafe() {
          var list = document.getElementById("cafeMenuList");
          if (!list) return;
          var MENUS = {
            drink: [
              ["ひだまりブレンド", "店主が毎朝焙煎する、看板の深煎りブレンド", 580],
              ["本日のシングルオリジン", "産地は店頭の黒板でお知らせします", 650],
              ["カフェラテ", "ラテアート付き。豆乳・オーツミルクに変更可", 620],
              ["カプチーノ", "ふわふわの泡とシナモンの香り", 620],
              ["アイスコーヒー", "水出しで8時間、すっきりした後味", 580],
              ["自家製レモネード", "国産レモンと蜂蜜の、やさしい甘さ", 600],
              ["季節のハーブティー", "今月はカモミールとレモングラス", 600],
              ["ココア", "カカオ70%の濃厚な一杯、ホイップのせ", 650]
            ],
            food: [
              ["ひだまりパンケーキ", "焼きたて3段重ね、季節のベリー添え", 1280],
              ["モーニングセット", "厚切りトースト・ゆで卵・本日のスープ（〜11時）", 850],
              ["自家製キッシュのランチ", "日替わりキッシュとサラダ、ドリンク付き", 1250],
              ["チキンと野菜のサンド", "自家製パンとグリルチキンのサンドイッチ", 980],
              ["ナポリタン", "喫茶店の味、太麺と濃いめのケチャップソース", 1050],
              ["本日のスープ", "季節の野菜をコトコト煮込んだポタージュ", 550]
            ],
            sweets: [
              ["季節のケーキ", "ショーケースからお選びください", 520],
              ["ベイクドチーズケーキ", "オープン当初からの定番、濃厚なしっとり感", 580],
              ["ガトーショコラ", "カカオの苦みがコーヒーによく合います", 580],
              ["プリン", "昔ながらの固めプリン、カラメルはほろ苦く", 480],
              ["スコーン（2個）", "クロテッドクリームと自家製ジャム付き", 650],
              ["アフォガート", "バニラアイスに熱いエスプレッソをかけて", 680]
            ]
          };
          function renderMenu(key) {
            list.innerHTML = MENUS[key].map(function (item) {
              return '<li><span class="name">' + item[0] + '<span class="desc">' + item[1] + '</span></span><span class="dots"></span><span class="price">¥' + item[2].toLocaleString("ja-JP") + "</span></li>";
            }).join("");
          }
          renderMenu("drink");
          document.querySelectorAll("[data-cafetab]").forEach(function (btn) {
            btn.addEventListener("click", function () {
              document.querySelectorAll("[data-cafetab]").forEach(function (b) { b.setAttribute("aria-selected", "false"); });
              btn.setAttribute("aria-selected", "true");
              renderMenu(btn.getAttribute("data-cafetab"));
            });
          });
        })();

        // ---------- cafe shared state (palette mode + selection) ----------
        var cfShared = { mode: "all", sel: null, onSel: null, partEl: null, partOrig: null, syncHint: null, restorePart: null };

        // ---------- cafe color wheel trial ----------
        (function cafeColor() {
          var view = document.getElementById("view-cafe");
          var wheel = document.getElementById("cfWheel");
          if (!view || !wheel) return;
          var handle = document.getElementById("cfWheelHandle");
          var sw = document.getElementById("cfWheelSw");
          var nm = document.getElementById("cfWheelName");
          var hx = document.getElementById("cfWheelHex");
          var chips = Array.prototype.slice.call(document.querySelectorAll("[data-cfhue]"));
          var DEFAULT_HUE = 30;
          var KEYS = ["--cf-bg", "--cf-ink", "--cf-acc", "--cf-line", "--cf-sub", "--cf-soft", "--cf-ghost", "--cf-navbg", "--cf-hl", "--cf-esp", "--cf-esp2", "--cf-espline", "--cf-darktx", "--cf-darkink", "--cf-darkacc", "--cf-darksub", "--cf-tabline", "--cf-dots", "--cf-deep", "--cf-tagline"];
          function hsl(h, s, l) { return "hsl(" + h + " " + s + "% " + l + "%)"; }
          function hexOf(h, s, l) {
            s /= 100; l /= 100;
            var a = s * Math.min(l, 1 - l);
            function f(n) {
              var k = (n + h / 30) % 12;
              return l - a * Math.max(-1, Math.min(k - 3, Math.min(9 - k, 1)));
            }
            function c(x) { var v = Math.round(255 * x).toString(16); return v.length < 2 ? "0" + v : v; }
            return ("#" + c(f(0)) + c(f(8)) + c(f(4))).toUpperCase();
          }
          function nameOf(h) {
            if (h < 15 || h >= 345) return "赤・ワイン系";
            if (h < 45) return "ブラウン・オレンジ系";
            if (h < 70) return "黄色・オーカー系";
            if (h < 100) return "黄緑・抹茶系";
            if (h < 160) return "緑系";
            if (h < 195) return "青緑・ミント系";
            if (h < 250) return "青・ネイビー系";
            if (h < 290) return "青紫・ラベンダー系";
            if (h < 320) return "紫系";
            return "ピンク・マゼンタ系";
          }
          function markChips(h) {
            chips.forEach(function (c) { c.setAttribute("aria-pressed", parseInt(c.getAttribute("data-cfhue"), 10) === h ? "true" : "false"); });
          }
          function paintCore(h) {
            handle.style.transform = "rotate(" + h + "deg)";
            var hex = hexOf(h, 52, 36);
            sw.style.background = hex;
            var label = h === DEFAULT_HUE ? "焙煎ブラウン系" : nameOf(h);
            nm.textContent = label;
            hx.textContent = hex;
            wheel.setAttribute("aria-valuenow", String(h));
            wheel.setAttribute("aria-valuetext", label);
            return hex;
          }
          // ---------- part mode: tap a material on the page to select it ----------
          function describeEl(el) {
            if (!el) return "";
            if (el.tagName === "IMG") {
              var alt = el.getAttribute("alt") || "";
              return "写真" + (alt ? "（" + alt.slice(0, 18) + "）" : "");
            }
            var t = (el.textContent || "").replace(/\s+/g, " ").trim();
            return t ? "「" + t.slice(0, 20) + (t.length > 20 ? "…" : "") + "」" : el.tagName;
          }
          function clearPartColors(el, orig) {
            if (!el || !orig) return;
            el.style.backgroundColor = orig.backgroundColor;
            el.style.color = orig.color;
            el.style.filter = orig.filter;
          }
          function restorePartAll() {
            if (cfShared.partEl && cfShared.partOrig) {
              var el = cfShared.partEl, og = cfShared.partOrig;
              clearPartColors(el, og);
              el.style.outline = og.outline;
              el.style.outlineOffset = og.outlineOffset;
            }
            cfShared.partEl = null;
            cfShared.partOrig = null;
            cfShared.partDesc = "";
          }
          function applyPart(h) {
            var el = cfShared.partEl;
            if (!el) return;
            var hex = hexOf(h, 52, 36);
            el.style.outline = "3px solid " + hex;
            el.style.outlineOffset = "2px";
            if (el.tagName === "IMG") {
              el.style.filter = "sepia(.45) saturate(2.4) hue-rotate(" + (((h - 38) % 360) + 360) % 360 + "deg)";
            } else {
              el.style.backgroundColor = hsl(h, 58, 84);
              el.style.color = hsl(h, 32, 18);
            }
          }
          function selectPart(el) {
            if (!el) { restorePartAll(); refreshMode(); return; }
            if (cfShared.partEl === el) { applyPart(parseInt(wheel.getAttribute("aria-valuenow"), 10) || DEFAULT_HUE); refreshMode(); return; }
            restorePartAll();
            cfShared.partEl = el;
            var orig = {};
            ["backgroundColor", "color", "filter", "outline", "outlineOffset"].forEach(function (p) { orig[p] = el.style[p] || ""; });
            cfShared.partOrig = orig;
            cfShared.partDesc = describeEl(el);
            applyPart(parseInt(wheel.getAttribute("aria-valuenow"), 10) || DEFAULT_HUE);
            refreshMode();
          }
          function pickTarget(t) {
            if (!t || t.nodeType !== 1) return null;
            // ヒーローは、文字の載る帯ではなく写真そのものを選ぶ
            if (t.closest) {
              var hero = t.closest(".cafe-hero");
              if (hero) { var him = hero.querySelector("img"); if (him) return him; }
            }
            var el = t, depth = 0;
            while (el && el !== view && depth < 7) {
              if (el.nodeType === 1) {
                var r = el.getBoundingClientRect();
                var tag = el.tagName;
                if (tag === "IMG") return el;
                if (tag === "FIGURE") { var fim = el.querySelector("img"); return fim || el; }
                if (tag === "SECTION" || tag === "ARTICLE" || tag === "LI" || tag === "TABLE" || tag === "H1" || tag === "H2" || tag === "H3") return el;
                if ((tag === "P" || tag === "A") && r.height >= 18) return el;
                if (r.width >= 120 && r.height >= 44 && tag !== "SPAN") return el;
              }
              el = el.parentElement; depth++;
            }
            return t;
          }
          view.addEventListener("click", function (e) {
            if (cfShared.mode !== "part") return;
            if (e.target.closest && e.target.closest(".cf-pop, .cf-tools, .cf-sel-layer, .cf-pick-hint, .backbar, .bnav, .legal-bar")) return;
            var el = pickTarget(e.target);
            if (!el) return;
            e.preventDefault();
            e.stopPropagation();
            selectPart(el);
          }, true);
          // タップ判定：click が届きにくいタッチ端末でも、指のタップで確実に選べるように
          var tapStart = null;
          view.addEventListener("touchstart", function (e) {
            if (cfShared.mode !== "part" || e.touches.length !== 1) { tapStart = null; return; }
            var t = e.touches[0];
            tapStart = { x: t.clientX, y: t.clientY, at: Date.now() };
          }, { passive: true });
          view.addEventListener("touchend", function (e) {
            if (!tapStart || cfShared.mode !== "part") { tapStart = null; return; }
            var t = e.changedTouches[0];
            var dx = t.clientX - tapStart.x, dy = t.clientY - tapStart.y;
            var quick = Date.now() - tapStart.at < 700;
            tapStart = null;
            if (!quick || dx * dx + dy * dy > 144) return; // スクロールやドラッグはタップとみなさない
            var target = document.elementFromPoint(t.clientX, t.clientY);
            if (!target || (target.closest && target.closest(".cf-pop, .cf-tools, .cf-sel-layer, .cf-pick-hint, .backbar, .bnav, .legal-bar"))) return;
            var el = pickTarget(target);
            if (!el) return;
            e.preventDefault(); // 直後の click で二重に処理しない
            selectPart(el);
          }, { passive: false });
          function apply(h) {
            h = ((Math.round(h) % 360) + 360) % 360;
            if (cfShared.mode === "part") {
              paintCore(h);
              applyPart(h);
              markChips(h);
              return;
            }
            var p = {
              "--cf-bg": hsl(h, 45, 96), "--cf-ink": hsl(h, 30, 17),
              "--cf-acc": hsl(h, 52, 36), "--cf-line": hsl(h, 38, 85),
              "--cf-sub": hsl(h, 22, 38), "--cf-soft": hsl(h, 44, 90),
              "--cf-ghost": hsl(h, 34, 66), "--cf-navbg": "hsla(" + h + ",45%,96%,.95)",
              "--cf-hl": hsl(h, 72, 83), "--cf-esp": hsl(h, 42, 9),
              "--cf-esp2": hsl(h, 36, 15), "--cf-espline": hsl(h, 34, 22),
              "--cf-darktx": hsl(h, 42, 86), "--cf-darkink": hsl(h, 45, 97),
              "--cf-darkacc": hsl(h, 74, 63), "--cf-darksub": hsl(h, 30, 74),
              "--cf-tabline": hsl(h, 36, 83), "--cf-dots": hsl(h, 34, 69),
              "--cf-deep": hsl(h, 74, 33), "--cf-tagline": hsl(h, 64, 45)
            };
            KEYS.forEach(function (k) { view.style.setProperty(k, p[k]); });
            paintCore(h);
            markChips(h);
          }
          function reset() {
            if (cfShared.mode === "part") {
              restorePartAll();
              handle.style.transform = "rotate(" + DEFAULT_HUE + "deg)";
              sw.style.background = "#8a5a2b";
              nm.textContent = "焙煎ブラウン系";
              hx.textContent = "#8A5A2B";
              wheel.setAttribute("aria-valuenow", String(DEFAULT_HUE));
              wheel.setAttribute("aria-valuetext", "焙煎ブラウン系");
              markChips(DEFAULT_HUE);
              refreshMode();
              return;
            }
            KEYS.forEach(function (k) { view.style.removeProperty(k); });
            handle.style.transform = "rotate(" + DEFAULT_HUE + "deg)";
            sw.style.background = "#8a5a2b";
            nm.textContent = "焙煎ブラウン系";
            hx.textContent = "#8A5A2B";
            wheel.setAttribute("aria-valuenow", String(DEFAULT_HUE));
            wheel.setAttribute("aria-valuetext", "焙煎ブラウン系");
            markChips(DEFAULT_HUE);
          }
          // ---------- palette mode: whole page vs selected range only ----------
          var modeAllBtn = document.getElementById("cfModeAll");
          var modePartBtn = document.getElementById("cfModePart");
          var modeNote = document.getElementById("cfModeNote");
          function refreshMode() {
            if (!modeAllBtn || !modePartBtn || !modeNote) return;
            var part = cfShared.mode === "part";
            modeAllBtn.setAttribute("aria-pressed", part ? "false" : "true");
            modePartBtn.setAttribute("aria-pressed", part ? "true" : "false");
            modePartBtn.disabled = false;
            view.classList.toggle("cf-picking", part);
            if (part) {
              modeNote.textContent = cfShared.partEl
                ? "部分指定：選択中の素材 " + describeEl(cfShared.partEl) + " だけに色が付きます（ページ全体の配色は変わりません）。別の素材をタップすると切り替わります。「元の色に戻す」で、この素材の色だけを戻せます。"
                : "部分指定：まず、ページ上の素材（写真・見出し・カードなど）をタップして選んでください。選んだ素材だけに色が付きます（全体の配色は変わりません）。ポップアップを閉じた状態でも、タップで選べます。";
            } else {
              modeNote.textContent = "全体：素材や範囲の選択は不要です。ホイールで選んだ1色を基準に、ページ全体の配色をその場で組み直します。「部分指定」に切り替えると、タップした素材だけに色を付けられます。";
            }
            if (cfShared.syncHint) cfShared.syncHint();
          }
          if (modeAllBtn && modePartBtn) {
            modeAllBtn.addEventListener("click", function () {
              cfShared.mode = "all";
              restorePartAll();
              refreshMode();
            });
            modePartBtn.addEventListener("click", function () {
              cfShared.mode = "part";
              refreshMode();
            });
            cfShared.onSel = refreshMode;
            cfShared.restorePart = restorePartAll;
            refreshMode();
          }

          var dragging = false;
          function hueFromEvent(e) {
            var r = wheel.getBoundingClientRect();
            var dx = e.clientX - (r.left + r.width / 2);
            var dy = e.clientY - (r.top + r.height / 2);
            return (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360;
          }
          wheel.addEventListener("pointerdown", function (e) {
            dragging = true;
            try { wheel.setPointerCapture(e.pointerId); } catch (err) {}
            apply(hueFromEvent(e));
            e.preventDefault();
          });
          wheel.addEventListener("pointermove", function (e) { if (dragging) apply(hueFromEvent(e)); });
          wheel.addEventListener("pointerup", function () { dragging = false; });
          wheel.addEventListener("pointercancel", function () { dragging = false; });
          // iOS Safari は touch-action を解釈せず、ドラッグをポップアップのスクロールに
          // 奪ってしまうため、タッチ操作は preventDefault 付きで明示的に受ける
          var tDragging = false;
          function touchHue(e) {
            var t = e.touches[0];
            if (!t) return null;
            var r = wheel.getBoundingClientRect();
            var dx = t.clientX - (r.left + r.width / 2);
            var dy = t.clientY - (r.top + r.height / 2);
            return (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360;
          }
          wheel.addEventListener("touchstart", function (e) {
            var h = touchHue(e);
            if (h === null) return;
            tDragging = true;
            apply(h);
            e.preventDefault();
          }, { passive: false });
          wheel.addEventListener("touchmove", function (e) {
            if (!tDragging) return;
            var h = touchHue(e);
            if (h !== null) apply(h);
            e.preventDefault();
          }, { passive: false });
          wheel.addEventListener("touchend", function () { tDragging = false; });
          wheel.addEventListener("touchcancel", function () { tDragging = false; });
          wheel.addEventListener("keydown", function (e) {
            var cur = parseInt(wheel.getAttribute("aria-valuenow"), 10) || 0;
            if (e.key === "ArrowRight" || e.key === "ArrowUp") { apply(cur + 3); e.preventDefault(); }
            else if (e.key === "ArrowLeft" || e.key === "ArrowDown") { apply(cur - 3); e.preventDefault(); }
          });
          chips.forEach(function (c) {
            c.addEventListener("click", function () { apply(parseInt(c.getAttribute("data-cfhue"), 10)); });
          });
          var resetBtn = document.getElementById("cfWheelReset");
          if (resetBtn) resetBtn.addEventListener("click", reset);
        })();

        // ---------- cafe preview tools: popup palette + free-transform range select ----------
        (function cafeTools() {
          var view = document.getElementById("view-cafe");
          var wheelBtn = document.getElementById("cfWheelBtn");
          var pop = document.getElementById("cfPop");
          var popClose = document.getElementById("cfPopClose");
          var selBtn = document.getElementById("cfSelBtn");
          var layer = document.getElementById("cfSelLayer");
          var rect = document.getElementById("cfSelRect");
          var tag = document.getElementById("cfSelTag");
          var doneBtn = document.getElementById("cfSelDone");
          var partsBtn = document.getElementById("cfPartsBtn");
          var partsPop = document.getElementById("cfPartsPop");
          var partsClose = document.getElementById("cfPartsClose");
          var sitesBtn = document.getElementById("cfSitesBtn");
          var sitesPop = document.getElementById("cfSitesPop");
          var sitesClose = document.getElementById("cfSitesClose");
          var gxPop = document.getElementById("gxPop");
          var gxPopClose = document.getElementById("gxPopClose");
          var gxPopLead = document.getElementById("gxPopLead");
          var toolsEl = document.getElementById("cfTools");
          var toolsHandle = document.getElementById("cfToolsHandle");
          var modeBadge = document.getElementById("cfModeBadge");
          var backEditBtn = document.getElementById("cfBackEdit");
          if (!view || !wheelBtn || !pop || !selBtn || !layer || !rect) return;

          var pickHint = document.getElementById("cfPickHint");
          var pickOpen = document.getElementById("cfPickOpen");
          var pickHintText = pickHint ? pickHint.querySelector("span") : null;
          function syncHint() {
            if (!pickHint) return;
            var show = cfShared.mode === "part" && currentBaseKey === "cafe" && currentBaseKey === editingBase && pop.hidden && (!partsPop || partsPop.hidden) && (!sitesPop || sitesPop.hidden) && (!gxPop || gxPop.hidden);
            pickHint.hidden = !show;
            if (show && pickHintText) {
              pickHintText.textContent = cfShared.partEl
                ? "選択中：" + (cfShared.partDesc || "素材") + " — 「色を選ぶ」から、この部分だけの色を変えられます"
                : "部分指定モード：色を付けたい素材（写真・見出し・カードなど）をタップしてください";
            }
          }
          cfShared.syncHint = syncHint;
          function setPop(open) {
            pop.hidden = !open;
            wheelBtn.setAttribute("aria-expanded", open ? "true" : "false");
            syncHint();
          }
          // ---------- popups are mutually exclusive: opening one closes the others ----------
          function setPartsPop(open) {
            if (!partsPop) return;
            partsPop.hidden = !open;
            if (partsBtn) partsBtn.setAttribute("aria-expanded", open ? "true" : "false");
            syncHint();
          }
          function setSitesPop(open) {
            if (!sitesPop) return;
            sitesPop.hidden = !open;
            if (sitesBtn) sitesBtn.setAttribute("aria-expanded", open ? "true" : "false");
            syncHint();
          }
          function setGxPop(open) {
            if (!gxPop) return;
            var wasOpen = !gxPop.hidden;
            gxPop.hidden = !open;
            if (useCafePalette()) wheelBtn.setAttribute("aria-expanded", "false");
            else wheelBtn.setAttribute("aria-expanded", open ? "true" : "false");
            if (wasOpen && !open) gxOnPopClose();
            if (open) gxOnPopOpen();
            syncHint();
          }
          function useCafePalette() { return currentBaseKey === "cafe" && currentBaseKey === editingBase; }
          function closeAllPops() { setPop(false); setPartsPop(false); setSitesPop(false); setGxPop(false); }
          wheelBtn.addEventListener("click", function () {
            if (!layer.hidden) setSelMode(false);
            if (useCafePalette()) { var open = pop.hidden; closeAllPops(); if (open) setPop(true); }
            else { var open2 = gxPop ? gxPop.hidden : true; closeAllPops(); if (open2) setGxPop(true); }
          });
          if (popClose) popClose.addEventListener("click", function () { setPop(false); });
          if (gxPopClose) gxPopClose.addEventListener("click", function () { setGxPop(false); });
          if (pickOpen) pickOpen.addEventListener("click", function () { closeAllPops(); setPop(true); });
          var pickEnd = document.getElementById("cfPickEnd");
          if (pickEnd) pickEnd.addEventListener("click", function () {
            // ヒントバーの「終了」：部分指定モードを抜けて、バーを確実に消す
            cfShared.mode = "all";
            if (cfShared.onSel) cfShared.onSel();
            if (pickHint) pickHint.hidden = true;
          });
          if (partsBtn && partsPop) partsBtn.addEventListener("click", function () { if (!layer.hidden) setSelMode(false); var open = partsPop.hidden; closeAllPops(); if (open) setPartsPop(true); });
          if (partsClose) partsClose.addEventListener("click", function () { setPartsPop(false); });
          if (sitesBtn && sitesPop) sitesBtn.addEventListener("click", function () { if (!layer.hidden) setSelMode(false); var open = sitesPop.hidden; closeAllPops(); if (open) { refreshSitesNow(); setSitesPop(true); } });
          if (sitesClose) sitesClose.addEventListener("click", function () { setSitesPop(false); });
          if (backEditBtn) backEditBtn.addEventListener("click", function () { location.hash = "#/base/" + editingBase; });

          // ---------- popups: drag the head to move / pull the corner grip to resize ----------
          var frontZ = 96;
          function makeMovable(popEl) {
            if (!popEl) return;
            // 中身をスクロール専用の内側に寄せ、角グリップがスクロールで流れないようにする
            var inner = document.createElement("div");
            inner.className = "cf-pop-scroll";
            while (popEl.firstChild) inner.appendChild(popEl.firstChild);
            popEl.appendChild(inner);
            var grip = document.createElement("i");
            grip.className = "cf-pop-grip";
            grip.setAttribute("aria-hidden", "true");
            popEl.appendChild(grip);
            var head = popEl.querySelector(".cf-pop-head");
            popEl.addEventListener("pointerdown", function () { popEl.style.zIndex = String(++frontZ); });
            function anchor() {
              var r = popEl.getBoundingClientRect();
              popEl.style.left = r.left + "px";
              popEl.style.top = r.top + "px";
              popEl.style.bottom = "auto";
              popEl.style.right = "auto";
              return r;
            }
            if (head) {
              head.addEventListener("pointerdown", function (e) {
                if (e.target.closest && e.target.closest("button")) return;
                var r = anchor();
                popEl.style.maxHeight = Math.max(170, window.innerHeight - r.top - 10) + "px";
                var dx = e.clientX - r.left, dy = e.clientY - r.top;
                try { head.setPointerCapture(e.pointerId); } catch (err) {}
                popEl.classList.add("cf-dragging");
                function mv(ev) {
                  var w = popEl.offsetWidth;
                  var x = Math.max(-(w - 90), Math.min(ev.clientX - dx, window.innerWidth - 90));
                  var y = Math.max(0, Math.min(ev.clientY - dy, window.innerHeight - 48));
                  popEl.style.left = x + "px";
                  popEl.style.top = y + "px";
                  popEl.style.maxHeight = Math.max(170, window.innerHeight - y - 10) + "px";
                }
                function up() {
                  head.removeEventListener("pointermove", mv);
                  head.removeEventListener("pointerup", up);
                  head.removeEventListener("pointercancel", up);
                  popEl.classList.remove("cf-dragging");
                }
                head.addEventListener("pointermove", mv);
                head.addEventListener("pointerup", up);
                head.addEventListener("pointercancel", up);
                e.preventDefault();
              });
            }
            grip.addEventListener("pointerdown", function (e) {
              var r = anchor();
              popEl.style.maxHeight = "none";
              var sx = e.clientX, sy = e.clientY;
              try { grip.setPointerCapture(e.pointerId); } catch (err) {}
              popEl.classList.add("cf-dragging");
              function mv(ev) {
                var w = Math.max(272, Math.min(r.width + (ev.clientX - sx), window.innerWidth - r.left - 6));
                var h = Math.max(180, Math.min(r.height + (ev.clientY - sy), window.innerHeight - r.top - 6));
                popEl.style.width = w + "px";
                popEl.style.height = h + "px";
              }
              function up() {
                grip.removeEventListener("pointermove", mv);
                grip.removeEventListener("pointerup", up);
                grip.removeEventListener("pointercancel", up);
                popEl.classList.remove("cf-dragging");
              }
              grip.addEventListener("pointermove", mv);
              grip.addEventListener("pointerup", up);
              grip.addEventListener("pointercancel", up);
              e.preventDefault();
              e.stopPropagation();
            });
            window.addEventListener("resize", function () {
              if (popEl.hidden || !popEl.style.top) return;
              var r = popEl.getBoundingClientRect();
              popEl.style.left = Math.max(0, Math.min(r.left, window.innerWidth - Math.min(r.width, 120))) + "px";
              popEl.style.top = Math.max(0, Math.min(r.top, window.innerHeight - 56)) + "px";
            });
          }
          makeMovable(pop);
          makeMovable(partsPop);
          makeMovable(sitesPop);
          makeMovable(gxPop);

          // ---------- toolbar itself is draggable (伝える道具は、邪魔にならない場所へ動かせる) ----------
          if (toolsEl && toolsHandle) {
            toolsHandle.addEventListener("pointerdown", function (e) {
              var r = toolsEl.getBoundingClientRect();
              toolsEl.style.left = r.left + "px";
              toolsEl.style.top = r.top + "px";
              toolsEl.style.bottom = "auto";
              toolsEl.style.right = "auto";
              var dx = e.clientX - r.left, dy = e.clientY - r.top;
              try { toolsHandle.setPointerCapture(e.pointerId); } catch (err) {}
              function mv(ev) {
                var x = Math.max(0, Math.min(ev.clientX - dx, window.innerWidth - 70));
                var y = Math.max(0, Math.min(ev.clientY - dy, window.innerHeight - 44));
                toolsEl.style.left = x + "px";
                toolsEl.style.top = y + "px";
              }
              function up() {
                toolsHandle.removeEventListener("pointermove", mv);
                toolsHandle.removeEventListener("pointerup", up);
                toolsHandle.removeEventListener("pointercancel", up);
              }
              toolsHandle.addEventListener("pointermove", mv);
              toolsHandle.addEventListener("pointerup", up);
              toolsHandle.addEventListener("pointercancel", up);
              e.preventDefault();
            });
          }

          // ---------- site list: 「表示中」 marker follows the currently open Base ----------
          function refreshSitesNow() {
            if (!sitesList) return;
            Array.prototype.forEach.call(sitesList.querySelectorAll(".cf-site"), function (row) {
              var a = row.querySelector(".links a");
              var nw = row.querySelector(".now");
              if (!a || !nw) return;
              var m = (a.getAttribute("href") || "").match(/#\/base\/([a-z]+)/);
              nw.style.display = m && m[1] === currentBaseKey ? "" : "none";
            });
          }

          // ---------- generic color preview: works on every Base (参照モード／カフェ以外の編集) ----------
          var gxWheel = document.getElementById("gxWheel");
          var gxHandle = document.getElementById("gxWheelHandle");
          var gxSw = document.getElementById("gxWheelSw");
          var gxNm = document.getElementById("gxWheelName");
          var gxHx = document.getElementById("gxWheelHex");
          var gxChips = Array.prototype.slice.call(document.querySelectorAll("[data-gxhue]"));
          var gxModeAllBtn = document.getElementById("gxModeAll");
          var gxModePartBtn = document.getElementById("gxModePart");
          var gxNote = document.getElementById("gxModeNote");
          var GX_DEFAULT = 30;
          var gxMode = "all";
          var gxHue = GX_DEFAULT;
          var gxAllImgs = null;
          var gxPartEl = null, gxPartOrig = null, gxPartDesc = "";
          function gxView() { return views[currentBaseKey] || null; }
          function gxHexOf(h, s, l) {
            s /= 100; l /= 100;
            var a = s * Math.min(l, 1 - l);
            function f(n) { var k = (n + h / 30) % 12; return l - a * Math.max(-1, Math.min(k - 3, Math.min(9 - k, 1))); }
            function c(x) { var v = Math.round(255 * x).toString(16); return v.length < 2 ? "0" + v : v; }
            return ("#" + c(f(0)) + c(f(8)) + c(f(4))).toUpperCase();
          }
          function gxNameOf(h) {
            if (h < 15 || h >= 345) return "赤・ワイン系";
            if (h < 45) return "ブラウン・オレンジ系";
            if (h < 70) return "黄色・オーカー系";
            if (h < 100) return "黄緑・抹茶系";
            if (h < 160) return "緑系";
            if (h < 195) return "青緑・ミント系";
            if (h < 250) return "青・ネイビー系";
            if (h < 290) return "青紫・ラベンダー系";
            if (h < 320) return "紫系";
            return "ピンク・マゼンタ系";
          }
          function gxPaintCore(h) {
            if (!gxWheel) return;
            gxHandle.style.transform = "rotate(" + h + "deg)";
            var hex = gxHexOf(h, 52, 36);
            gxSw.style.background = hex;
            gxNm.textContent = gxNameOf(h);
            gxHx.textContent = hex;
            gxWheel.setAttribute("aria-valuenow", String(h));
            gxWheel.setAttribute("aria-valuetext", gxNameOf(h));
            gxChips.forEach(function (c) { c.setAttribute("aria-pressed", parseInt(c.getAttribute("data-gxhue"), 10) === h ? "true" : "false"); });
          }
          function gxApplyAll(h) {
            var v = gxView();
            if (!v) return;
            if (!gxAllImgs) {
              gxAllImgs = [];
              Array.prototype.forEach.call(v.querySelectorAll("img"), function (im) { gxAllImgs.push({ el: im, f: im.style.filter || "" }); });
            }
            var rot = (((h - GX_DEFAULT) % 360) + 360) % 360;
            if (rot > 180) rot -= 360;
            gxAllImgs.forEach(function (r) { r.el.style.filter = "sepia(.38) saturate(2.1) hue-rotate(" + rot + "deg)"; });
          }
          function gxClearAll() {
            if (gxAllImgs) { gxAllImgs.forEach(function (r) { r.el.style.filter = r.f; }); gxAllImgs = null; }
          }
          function gxRestorePart() {
            if (gxPartEl && gxPartOrig) {
              var el = gxPartEl, og = gxPartOrig;
              el.style.backgroundColor = og.backgroundColor;
              el.style.color = og.color;
              el.style.filter = og.filter;
              el.style.outline = og.outline;
              el.style.outlineOffset = og.outlineOffset;
            }
            gxPartEl = null; gxPartOrig = null; gxPartDesc = "";
          }
          function gxApplyPart(h) {
            var el = gxPartEl;
            if (!el) return;
            el.style.outline = "3px solid " + gxHexOf(h, 52, 36);
            el.style.outlineOffset = "2px";
            if (el.tagName === "IMG") {
              var rot = (((h - 38) % 360) + 360) % 360;
              el.style.filter = "sepia(.45) saturate(2.4) hue-rotate(" + rot + "deg)";
            } else {
              el.style.backgroundColor = "hsl(" + h + " 58% 84%)";
              el.style.color = "hsl(" + h + " 32% 18%)";
            }
          }
          function gxDescribe(el) {
            if (!el) return "";
            if (el.tagName === "IMG") { var alt = el.getAttribute("alt") || ""; return "写真" + (alt ? "（" + alt.slice(0, 18) + "）" : ""); }
            var t = (el.textContent || "").replace(/\s+/g, " ").trim();
            return t ? "「" + t.slice(0, 20) + (t.length > 20 ? "…" : "") + "」" : el.tagName;
          }
          function gxPickTarget(t) {
            var v = gxView();
            if (!v || !t || t.nodeType !== 1) return null;
            var el = t, depth = 0;
            while (el && el !== v && depth < 7) {
              if (el.nodeType === 1) {
                var r = el.getBoundingClientRect();
                var tag = el.tagName;
                if (tag === "IMG") return el;
                if (tag === "FIGURE") { var fim = el.querySelector("img"); return fim || el; }
                if (tag === "SECTION" || tag === "ARTICLE" || tag === "LI" || tag === "TABLE" || tag === "H1" || tag === "H2" || tag === "H3") return el;
                if ((tag === "P" || tag === "A") && r.height >= 18) return el;
                if (r.width >= 120 && r.height >= 44 && tag !== "SPAN") return el;
              }
              el = el.parentElement; depth++;
            }
            return t;
          }
          function gxSelectPart(el) {
            if (!el) { gxRestorePart(); gxRefreshNote(); return; }
            if (gxPartEl !== el) {
              gxRestorePart();
              gxPartEl = el;
              var og = {};
              ["backgroundColor", "color", "filter", "outline", "outlineOffset"].forEach(function (p) { og[p] = el.style[p] || ""; });
              gxPartOrig = og;
              gxPartDesc = gxDescribe(el);
            }
            gxApplyPart(gxHue);
            gxRefreshNote();
          }
          function gxRefreshNote() {
            if (gxModeAllBtn) gxModeAllBtn.setAttribute("aria-pressed", gxMode === "all" ? "true" : "false");
            if (gxModePartBtn) gxModePartBtn.setAttribute("aria-pressed", gxMode === "part" ? "true" : "false");
            document.body.classList.toggle("gx-picking", gxMode === "part" && gxPop && !gxPop.hidden);
            if (!gxNote) return;
            var ref = document.body.classList.contains("ref-mode");
            if (gxMode === "part") {
              gxNote.textContent = gxPartEl
                ? "部分指定：選択中の素材 " + gxDescribe(gxPartEl) + " だけに色が付いています。別の素材をタップすると切り替わります。" + (ref ? "このBaseは参照中なので、パレットを閉じると元に戻ります。" : "「プレビューを元に戻す」で戻せます。")
                : "部分指定：パレットを開いたまま、ページ上の素材（写真・見出し・カードなど）をタップして選んでください。選んだ部分だけに色が付きます。";
            } else {
              gxNote.textContent = "全体の色味：ホイールで選んだ色相に、ページの写真の色味ごとプレビューが寄ります。" + (ref ? "このBaseは参照中なので、パレットを閉じると元に戻ります。" : "気に入らなければ「プレビューを元に戻す」で戻せます。");
            }
          }
          function gxApply(h) {
            gxHue = ((Math.round(h) % 360) + 360) % 360;
            gxPaintCore(gxHue);
            if (gxMode === "part") gxApplyPart(gxHue);
            else gxApplyAll(gxHue);
          }
          function gxResetPreview() {
            gxClearAll();
            gxRestorePart();
            gxHue = GX_DEFAULT;
            if (gxWheel) gxPaintCore(GX_DEFAULT);
            gxRefreshNote();
          }
          function gxOnPopOpen() {
            if (gxPopLead) {
              gxPopLead.textContent = document.body.classList.contains("ref-mode")
                ? "このBaseは「参照中」です。ここでの色変更は、AIに「この部分を、この色に」と伝えるためのプレビューだけ。保存はされず、パレットを閉じると元の色に戻ります。実際に変えるのはAIです。パレットは見出しをドラッグで移動、右下の角でリサイズできます。"
                : "このBaseをベースに編集中です。色プレビューで「この部分を、この色に」を見せられます。プレビューは「プレビューを元に戻す」でいつでも戻せます。実際に変えるのはAIです。パレットは見出しをドラッグで移動、右下の角でリサイズできます。";
            }
            gxRefreshNote();
          }
          function gxOnPopClose() {
            // 参照中は保存できない：閉じたら必ず元に戻す
            if (document.body.classList.contains("ref-mode")) gxResetPreview();
            document.body.classList.remove("gx-picking");
          }
          if (gxModeAllBtn) gxModeAllBtn.addEventListener("click", function () { gxMode = "all"; gxRestorePart(); gxRefreshNote(); });
          if (gxModePartBtn) gxModePartBtn.addEventListener("click", function () { gxMode = "part"; gxClearAll(); gxRefreshNote(); });
          var gxResetBtn = document.getElementById("gxWheelReset");
          if (gxResetBtn) gxResetBtn.addEventListener("click", function () { gxResetPreview(); });
          gxChips.forEach(function (c) { c.addEventListener("click", function () { gxApply(parseInt(c.getAttribute("data-gxhue"), 10)); }); });
          if (gxWheel) {
            var gxDragging = false;
            function gxHueFromEvent(e) {
              var r = gxWheel.getBoundingClientRect();
              var dx = e.clientX - (r.left + r.width / 2);
              var dy = e.clientY - (r.top + r.height / 2);
              return (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360;
            }
            gxWheel.addEventListener("pointerdown", function (e) { gxDragging = true; try { gxWheel.setPointerCapture(e.pointerId); } catch (err) {} gxApply(gxHueFromEvent(e)); e.preventDefault(); });
            gxWheel.addEventListener("pointermove", function (e) { if (gxDragging) gxApply(gxHueFromEvent(e)); });
            gxWheel.addEventListener("pointerup", function () { gxDragging = false; });
            gxWheel.addEventListener("pointercancel", function () { gxDragging = false; });
            var gxTDrag = false;
            function gxTouchHue(e) {
              var t = e.touches[0];
              if (!t) return null;
              var r = gxWheel.getBoundingClientRect();
              var dx = t.clientX - (r.left + r.width / 2);
              var dy = t.clientY - (r.top + r.height / 2);
              return (Math.atan2(dx, -dy) * 180 / Math.PI + 360) % 360;
            }
            gxWheel.addEventListener("touchstart", function (e) { var h = gxTouchHue(e); if (h === null) return; gxTDrag = true; gxApply(h); e.preventDefault(); }, { passive: false });
            gxWheel.addEventListener("touchmove", function (e) { if (!gxTDrag) return; var h = gxTouchHue(e); if (h !== null) gxApply(h); e.preventDefault(); }, { passive: false });
            gxWheel.addEventListener("touchend", function () { gxTDrag = false; });
            gxWheel.addEventListener("touchcancel", function () { gxTDrag = false; });
            gxWheel.addEventListener("keydown", function (e) {
              if (e.key === "ArrowRight" || e.key === "ArrowUp") { gxApply(gxHue + 3); e.preventDefault(); }
              else if (e.key === "ArrowLeft" || e.key === "ArrowDown") { gxApply(gxHue - 3); e.preventDefault(); }
            });
          }
          document.addEventListener("click", function (e) {
            if (gxMode !== "part" || !gxPop || gxPop.hidden) return;
            var v = gxView();
            if (!v || !v.contains(e.target)) return;
            if (e.target.closest && e.target.closest(".cf-pop, .cf-tools, .cf-sel-layer, .cf-pick-hint, .backbar, .bnav, .legal-bar")) return;
            var el = gxPickTarget(e.target);
            if (!el) return;
            e.preventDefault();
            e.stopPropagation();
            gxSelectPart(el);
          }, true);

          // ---------- route change: transient tools always reset (ヒントバーが残り続けないように) ----------
          cfRouteReset = function (key) {
            closeAllPops();
            if (!layer.hidden) setSelMode(false);
            if (cfShared.restorePart) cfShared.restorePart();
            if (cfShared.mode !== "all") { cfShared.mode = "all"; if (cfShared.onSel) cfShared.onSel(); }
            if (pickHint) pickHint.hidden = true;
            gxResetPreview();
            document.body.classList.remove("gx-picking");
            var ref = key !== "index" && key !== editingBase;
            if (modeBadge) modeBadge.textContent = key === "index" ? "伝える道具" : (ref ? "参照中：" + (BASE_NAMES[key] || "") : "編集中：" + editingName);
            if (backEditBtn) backEditBtn.hidden = !ref;
            refreshSitesNow();
          };

          // ---------- parts library: the named "how to show it" parts ----------
          function copyText(text, btn) {
            function done() {
              var old = btn.textContent;
              btn.textContent = "コピーしました";
              btn.classList.add("done");
              setTimeout(function () { btn.textContent = old; btn.classList.remove("done"); }, 1800);
            }
            function fallback() {
              var ta = document.createElement("textarea");
              ta.value = text;
              ta.style.position = "fixed";
              ta.style.opacity = "0";
              document.body.appendChild(ta);
              ta.select();
              try { document.execCommand("copy"); } catch (e) {}
              document.body.removeChild(ta);
              done();
            }
            if (navigator.clipboard && navigator.clipboard.writeText) {
              navigator.clipboard.writeText(text).then(done, fallback);
            } else fallback();
          }
          var PARTS = [
            { no: "P-01", name: "スクラブヒーロー", scene: "トップの第一印象", phrase: "トップは「スクラブヒーロー」で。最後の画をヒーローにして" },
            { no: "P-02", name: "寄り続けるヒーロー", scene: "トップ／静かな高級感", phrase: "トップは「寄り続けるヒーロー」で、静かに寄せて" },
            { no: "P-03", name: "コース・シーケンス", scene: "コース料理の紹介", phrase: "コース紹介は「コース・シーケンス」で。全体から一品ずつアップに" },
            { no: "P-04", name: "寄り続けるアップ", scene: "焼き物・揚げ物／シズル感", phrase: "焼き物の写真は「寄り続けるアップ」でシズル感を出して" },
            { no: "P-05", name: "クロスフェード切替", scene: "デザート／品数のアピール", phrase: "デザートは「クロスフェード切替」で、品名と価格も一緒に" },
            { no: "P-06", name: "スクロールで寄るズーム", scene: "写真全般／読み進める途中", phrase: "途中の写真は「スクロールで寄るズーム」にして" },
            { no: "P-07", name: "速度差パララックス", scene: "店内・空間の紹介", phrase: "店内の紹介は「速度差パララックス」で。背景はゆっくり、文字は速く" },
            { no: "P-08", name: "固定背景のぞき見", scene: "ページ全体の世界観づくり", phrase: "ページ全体は「固定背景のぞき見」で。背景に店内を敷いて" },
            { no: "P-09", name: "画像テープ", scene: "区切り／品数の多さを見せる", phrase: "区切りに「画像テープ」を2段、逆向きで流して" },
            { no: "P-10", name: "文字テープ", scene: "区切り／派手な演出", phrase: "区切りは「文字テープ」で。店名を斜めに流して" },
            { no: "P-11", name: "斜めギャラリー", scene: "写真の一覧／ギャラリー", phrase: "写真の一覧は「斜めギャラリー」で並べて" },
            { no: "P-12", name: "上から落ちてくる", scene: "入り方／派手な演出", phrase: "ギャラリーは「上から落ちてくる」で入れて" }
          ];
          var partsList = document.getElementById("cfPartsList");
          if (partsList) {
            PARTS.forEach(function (p) {
              var row = document.createElement("div");
              row.className = "cf-part";
              var no = document.createElement("span");
              no.className = "no";
              no.textContent = p.no;
              var tx = document.createElement("div");
              tx.className = "tx";
              var b = document.createElement("b");
              b.textContent = p.name;
              var s = document.createElement("span");
              s.textContent = "場面：" + p.scene;
              tx.appendChild(b);
              tx.appendChild(s);
              var btn = document.createElement("button");
              btn.type = "button";
              btn.className = "cf-copy";
              btn.textContent = "指定例をコピー";
              btn.addEventListener("click", function () { copyText(p.phrase, btn); });
              row.appendChild(no);
              row.appendChild(tx);
              row.appendChild(btn);
              partsList.appendChild(row);
            });
          }

          // ---------- site list: every Base, openable from inside the preview ----------
          var SITES = [
            { name: "PLASMA FESTIVAL 2027", genre: "イベント・フェス", img: "/base/assets/7862a49e9d002099.jpg", alt: "音楽フェスティバル PLASMA FESTIVAL のステージと観客", links: [["開く", "#/base/festival"]] },
            { name: "LUMIÈRE（ルミエール）", genre: "美容室", img: "/base/assets/933e34151ca642cf.jpg", alt: "ヘアサロン LUMIÈRE の店内とモデル", links: [["通常版", "#/base/salon"], ["スクラブ版", "#/base/salon-scrub"]] },
            { name: "Clair（クレール）", genre: "エステサロン", img: "/base/assets/aaf5ab2309a5178b.webp", alt: "エステサロン Clair の施術風景", links: [["通常版", "#/base/esthe"], ["スクラブ版", "#/base/esthe-scrub"]] },
            { name: "ひだまり珈琲", genre: "カフェ・飲食", img: "/base/assets/edf4f151ead513f4.jpg", alt: "カフェ ひだまり珈琲 の店内", now: true, links: [["通常版", "#/base/cafe"], ["スクラブ版", "#/base/cafe-scrub"]] },
            { name: "株式会社あおい製作所", genre: "企業・製造業", img: "/base/assets/924b13a404af8a9f.jpg", alt: "株式会社あおい製作所の本社工場", links: [["通常版", "#/base/company"], ["スクラブ版", "#/base/company-scrub"]] },
            { name: "DX-taro.", genre: "サービス紹介・LP", img: "/base/assets/2d255680df8ac5ba.webp", alt: "DX-taro のヒーロービジュアル", links: [["開く", "#/base/dxtaro"]] },
            { name: "そらいろマルシェ", genre: "マルシェ・イベント", img: "/base/assets/635f1a2e6e43dad9.jpg", alt: "テントとガーランドでにぎわう、そらいろマルシェの市場", links: [["通常版", "#/base/marche"], ["スクラブ版", "#/base/marche-scrub"]] },
            { name: "ひかりクリニック", genre: "クリニック・医院", img: "/base/assets/ca89d8da182b44f6.jpg", alt: "自然光の入る、ひかりクリニックの待合室", links: [["通常版", "#/base/clinic"], ["スクラブ版", "#/base/clinic-scrub"]] },
            { name: "料亭旅館 月待庵", genre: "旅館・温泉宿", img: "/base/assets/be58ab5707102cb9.jpg", alt: "月待庵の庭園と宿の佇まい", links: [["通常版", "#/base/ryokan"], ["スクラブ版", "#/base/ryokan-scrub"]] },
            { name: "料亭 松廼家", genre: "料亭・会席", img: "/base/assets/2dd1b00a9c8d3b18.jpg", alt: "松廼家の会席料理の膳", links: [["通常版", "#/base/ryotei"], ["スクラブ版", "#/base/ryotei-scrub"]] },
            { name: "メゾン・オベール", genre: "フレンチ", img: "/base/assets/aac24fc02ef75bf1.jpg", alt: "メゾン・オベールのメイン料理", links: [["通常版", "#/base/french"], ["スクラブ版", "#/base/french-scrub"]] },
            { name: "SUNNY SIDE DINER", genre: "アメリカンダイナー", img: "/base/assets/dd8aea87b89e030c.jpg", alt: "赤いブース席のある、SUNNY SIDE DINER の店内", links: [["通常版", "#/base/diner"], ["スクラブ版", "#/base/diner-scrub"]] },
            { name: "トラットリア・ヴェルデ", genre: "イタリアン", img: "/base/assets/70dfcd984b2afb98.jpg", alt: "薪窯で焼き上げたマルゲリータピッツァ", links: [["通常版", "#/base/verde"], ["スクラブ版", "#/base/verde-scrub"]] },
            { name: "炭火酒場 ほむら", genre: "居酒屋", img: "/base/assets/2537d1f2cea617c2.jpg", alt: "提灯の灯る、炭火酒場ほむらのカウンター", links: [["通常版", "#/base/homura"], ["スクラブ版", "#/base/homura-scrub"]] },
            { name: "オステリア・ルーチェ", genre: "イタリアン", img: "/base/assets/90334180e36213bd.jpg", alt: "レンガ壁とワイン棚のある、オステリア・ルーチェの店内", links: [["通常版", "#/base/luce"], ["スクラブ版", "#/base/luce-scrub"]] },
            { name: "デイサービス ひだまりの家", genre: "デイサービス・介護", img: "/base/assets/ad3b564fc5ba4d85.jpg", alt: "デイサービス ひだまりの家で笑うご利用者", links: [["通常版", "#/base/dayservice"], ["スクラブ版", "#/base/dayservice-scrub"]] },
            { name: "ケアホーム あおぞら苑", genre: "老人ホーム・介護", img: "/base/assets/c5a4fe35aec4a7b3.jpg", alt: "ケアホーム あおぞら苑の館内", links: [["通常版", "#/base/carehome"], ["スクラブ版", "#/base/carehome-scrub"]] },
            { name: "あおぞらエクスプレス", genre: "運送・物流", img: "/base/assets/4e0b02b870519293.jpg", alt: "あおぞらエクスプレスのトラック", links: [["通常版", "#/base/transport"], ["スクラブ版", "#/base/transport-scrub"]] },
            { name: "グループホーム さくら庵", genre: "グループホーム・介護", img: "/base/assets/f33a4eacec6039ac.jpg", alt: "グループホーム さくら庵の建物外観", links: [["通常版", "#/base/grouphome"], ["スクラブ版", "#/base/grouphome-scrub"]] },
            { name: "さくら歯科クリニック", genre: "歯科医院", img: "/base/assets/b8a6217f6b24be46.jpg", alt: "さくら歯科クリニックの院内", links: [["通常版", "#/base/dental"], ["スクラブ版", "#/base/dental-scrub"]] },
            { name: "まるごと市場 ひだまり", genre: "スーパーマーケット", img: "/base/assets/e65354f5069e825c.jpg", alt: "まるごと市場 ひだまりの店内と売り場", links: [["通常版", "#/base/market"], ["スクラブ版", "#/base/market-scrub"]] },
            { name: "道の駅 もみじ谷", genre: "道の駅・直売所", img: "/base/assets/e8e1ef38e2bee9c5.jpg", alt: "グレーの瓦屋根が幾重にも連なる、道の駅 もみじ谷の駅舎と広い駐車場", links: [["通常版", "#/base/roadside"], ["スクラブ版", "#/base/roadside-scrub"]] },
            { name: "すまいる不動産", genre: "不動産会社", img: "/base/assets/895c6bdcd6fbfcc9.jpg", alt: "青空の下のJR大宮駅と駅前広場", links: [["通常版", "#/base/estate"], ["スクラブ版", "#/base/estate-scrub"]] },
            { name: "ドライブ工房", genre: "中古車販売店", img: "/base/assets/68fd364674986f4f.jpg", alt: "ドライブ工房の展示場に並ぶ中古車の列", links: [["通常版", "#/base/usedcar"], ["スクラブ版", "#/base/usedcar-scrub"]] },
            { name: "鈑金工房 玄火", genre: "板金塗装工場", img: "/base/assets/f7be0b55b122eadb.jpg", alt: "溶接の火花を散らしながら車体フレームを修理する玄火の職人", links: [["通常版", "#/base/bankin"], ["スクラブ版", "#/base/bankin-scrub"]] },
            { name: "GARAGE APEX", genre: "チューニングショップ", img: "/base/assets/5f8ec55f9bb303de.jpg", alt: "暗いガレージに佇む黒のGRスープラ（デモカー）のサイドビュー", links: [["通常版", "#/base/tuning"], ["スクラブ版", "#/base/tuning-scrub"]] },
            { name: "ペダル工房 SETAGAYA", genre: "自転車販売店", img: "/base/assets/268bc3835b5d455b.jpg", alt: "色とりどりの自転車が並ぶペダル工房の店先・店内", links: [["通常版", "#/base/bicycle"], ["スクラブ版", "#/base/bicycle-scrub"]] },
            { name: "八百屋 まる八", genre: "八百屋", img: "/base/assets/3bd6b0a02062d0c6.jpg", alt: "朝の光の中で色とりどりの野菜が並ぶ、まる八の店先", links: [["通常版", "#/base/yaoya"], ["スクラブ版", "#/base/yaoya-scrub"]] },
            { name: "麺屋 たまき", genre: "ラーメン店", img: "/base/assets/67b8250b47b1201c.png", alt: "湯気の立つらぁ麺から箸で麺を持ち上げる、麺屋 たまきの一杯", links: [["通常版", "#/base/ramen"], ["スクラブ版", "#/base/ramen-scrub"]] },
            { name: "鮨 魚辰", genre: "寿司店", img: "/base/assets/35bb453950f51e5c.jpg", alt: "カウンターで鮨を握る大将。目の前にネタケースと旬の魚が並ぶ店内", links: [["通常版", "#/base/sushi"], ["スクラブ版", "#/base/sushi-scrub"]] },
            { name: "手打ちそば 玄庵", genre: "そば店", img: "/base/assets/e8d8491c1aa334b5.jpg", alt: "ざるに盛った手打ちそばを、藍染のそば猪口のつゆにつけるところ", links: [["通常版", "#/base/soba"], ["スクラブ版", "#/base/soba-scrub"]] },
          ];
          var sitesList = document.getElementById("cfSitesList");
          if (sitesList) {
            SITES.forEach(function (st) {
              var row = document.createElement("div");
              row.className = "cf-site";
              var im = document.createElement("img");
              im.src = st.img;
              im.alt = st.alt;
              im.loading = "lazy";
              var tx = document.createElement("div");
              tx.className = "tx";
              var b = document.createElement("b");
              b.textContent = st.name;
              var nw = document.createElement("span");
              nw.className = "now";
              nw.textContent = "表示中";
              if (!st.now) nw.style.display = "none";
              b.appendChild(nw);
              var g = document.createElement("span");
              g.className = "genre";
              g.textContent = st.genre;
              tx.appendChild(b);
              tx.appendChild(g);
              var links = document.createElement("div");
              links.className = "links";
              st.links.forEach(function (lk, i) {
                var a = document.createElement("a");
                a.href = lk[1];
                a.textContent = lk[0];
                if (i === 0) a.className = "main";
                a.addEventListener("click", function () { closeAllPops(); });
                links.appendChild(a);
              });
              row.appendChild(im);
              row.appendChild(tx);
              row.appendChild(links);
              sitesList.appendChild(row);
            });
          }

          var MIN = 24;
          var sel = null; // {x,y,w,h} in viewport coords (layer is fixed inset:0)
          function render() {
            cfShared.sel = sel ? { x: sel.x + window.scrollX, y: sel.y + window.scrollY, w: sel.w, h: sel.h } : null;
            if (cfShared.onSel) cfShared.onSel();
            if (!sel) { rect.hidden = true; return; }
            rect.hidden = false;
            rect.style.left = sel.x + "px";
            rect.style.top = sel.y + "px";
            rect.style.width = sel.w + "px";
            rect.style.height = sel.h + "px";
            tag.textContent = "選択中 " + Math.round(sel.w) + " × " + Math.round(sel.h) + " px";
            tag.style.top = sel.y < 44 ? "calc(100% + 8px)" : "-30px";
          }
          function setSelMode(on) {
            layer.hidden = !on;
            selBtn.setAttribute("aria-pressed", on ? "true" : "false");
            if (on) { if (pickHint) pickHint.hidden = true; }
            else syncHint();
            if (on) {
              // 前回の選択が残っていれば復元する（部分指定の色付けと行き来できるように）
              if (!sel && cfShared.sel) {
                sel = { x: cfShared.sel.x - window.scrollX, y: cfShared.sel.y - window.scrollY, w: cfShared.sel.w, h: cfShared.sel.h };
              }
              render();
            } else {
              drag = null;
            }
          }
          selBtn.addEventListener("click", function () {
            var on = layer.hidden;
            if (on) closeAllPops();
            setSelMode(on);
          });
          if (doneBtn) doneBtn.addEventListener("click", function () { setSelMode(false); });
          document.addEventListener("keydown", function (e) {
            if (e.key !== "Escape" || !document.body.classList.contains("base-open")) return;
            if (!layer.hidden) setSelMode(false);
            else if (!pop.hidden) setPop(false);
            else if (gxPop && !gxPop.hidden) setGxPop(false);
            else if (partsPop && !partsPop.hidden) setPartsPop(false);
            else if (sitesPop && !sitesPop.hidden) setSitesPop(false);
          });

          var drag = null;
          function clampRect() {
            var vw = window.innerWidth, vh = window.innerHeight;
            sel.w = Math.max(MIN, Math.min(sel.w, vw));
            sel.h = Math.max(MIN, Math.min(sel.h, vh));
            sel.x = Math.max(0, Math.min(sel.x, vw - sel.w));
            sel.y = Math.max(0, Math.min(sel.y, vh - sel.h));
          }
          layer.addEventListener("pointerdown", function (e) {
            if (e.target.closest(".cf-sel-hint")) return;
            var dir = e.target.getAttribute && e.target.getAttribute("data-dir");
            var px = e.clientX, py = e.clientY;
            if (dir && sel) {
              drag = { mode: "resize", dir: dir, sx: px, sy: py, o: { x: sel.x, y: sel.y, w: sel.w, h: sel.h } };
            } else if (sel && px >= sel.x && px <= sel.x + sel.w && py >= sel.y && py <= sel.y + sel.h) {
              drag = { mode: "move", sx: px, sy: py, o: { x: sel.x, y: sel.y, w: sel.w, h: sel.h } };
            } else {
              sel = { x: px, y: py, w: 0, h: 0 };
              drag = { mode: "draw", sx: px, sy: py };
              render();
            }
            try { layer.setPointerCapture(e.pointerId); } catch (err) {}
            e.preventDefault();
          });
          layer.addEventListener("pointermove", function (e) {
            if (!drag || !sel) return;
            var px = e.clientX, py = e.clientY;
            if (drag.mode === "draw") {
              sel.x = Math.min(drag.sx, px);
              sel.y = Math.min(drag.sy, py);
              sel.w = Math.abs(px - drag.sx);
              sel.h = Math.abs(py - drag.sy);
            } else if (drag.mode === "move") {
              sel.x = drag.o.x + (px - drag.sx);
              sel.y = drag.o.y + (py - drag.sy);
              sel.w = drag.o.w; sel.h = drag.o.h;
              clampRect();
            } else if (drag.mode === "resize") {
              var o = drag.o, d = drag.dir;
              var l = o.x, t = o.y, r = o.x + o.w, b = o.y + o.h;
              if (d.indexOf("e") >= 0) r = px;
              if (d.indexOf("s") >= 0) b = py;
              if (d.indexOf("w") >= 0) l = px;
              if (d.indexOf("n") >= 0) t = py;
              if (r - l < MIN) { if (d.indexOf("w") >= 0) l = r - MIN; else r = l + MIN; }
              if (b - t < MIN) { if (d.indexOf("n") >= 0) t = b - MIN; else b = t + MIN; }
              sel.x = l; sel.y = t; sel.w = r - l; sel.h = b - t;
              clampRect();
            }
            render();
          });
          function endDrag() {
            if (drag && drag.mode === "draw" && sel && (sel.w < 8 || sel.h < 8)) { sel = null; render(); }
            drag = null;
          }
          layer.addEventListener("pointerup", endDrag);
          layer.addEventListener("pointercancel", endDrag);
        })();

        // ---------- legal docs (業種別に内容を出し分け) ----------
        var LEGAL = {
          festival: { op: "PLASMA FESTIVAL実行委員会", rep: "実行委員長　佐藤 蓮", addr: "〒135-0063 東京都江東区有明0-0-0（架空の主催者情報です）", tel: "050-0000-0000（架空の番号です）", mail: "info@plasma-festival.example.jp", court: "東京地方裁判所",
            service: "音楽フェスティバル「PLASMA FESTIVAL 2027」の公式サイトおよびチケット販売サービス",
            contract: "チケットの購入申し込みに対し、決済が完了した時点で売買契約が成立します。",
            fees: "チケット料金は券種ごとに本サイトのTICKETSに表示する金額（税込）です。1日券 GA ¥14,800／VIP ¥28,800、2日通し GA ¥25,800／VIP ¥49,800／PLATINUM ¥98,000。",
            extra: "発券手数料はかかりません。電子チケットのみのため、送料もかかりません。",
            pay: "クレジットカード、コンビニ決済", paytime: "購入手続き時に一括でお支払いいただきます。",
            cancel: "お客様都合によるキャンセル・変更・払い戻しはできません。公演が中止になった場合はチケット代金を全額返金し、延期の場合はチケットはそのまま有効です。",
            delivery: "購入完了後ただちに、電子チケット（QRコード）をマイページとメールで交付します。",
            personal: ["購入者の氏名・メールアドレス", "チケットの購入履歴および決済に関する情報", "公式リセールの出品・購入に関する情報"],
            purpose: "チケットの販売・交付、公演に関するご連絡、不正転売の防止、およびこれらに付随する業務のために利用します。",
            delegate: "決済処理は決済代行会社に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          salon: { op: "LUMIÈRE（ルミエール）", rep: "代表　佐伯 美咲", addr: "〒107-0062 東京都港区南青山3-4-5 ルミエールビル 1F", tel: "03-5570-0123", mail: "reserve@lumiere-salon.example.jp", court: "東京地方裁判所",
            service: "ヘアサロン「LUMIÈRE」の店舗サイト、来店予約の受付、回数券・定期プランの販売、および店販品の通信販売サービス",
            contract: "来店予約は、店舗からの確定連絡をもって成立します。回数券・定期プランは、契約書面の内容にご署名いただいた時点で契約が成立します。通信販売は、注文確認メールの送信時点で売買契約が成立します。",
            fees: "施術料金・回数券の価格は、本サイトのメニュー表示および契約書面に記載する金額（税込）です。店販品の価格は各商品の表示によります。",
            extra: "店販品の通信販売には送料 ¥550（全国一律）がかかります。来店予約・回数券に追加料金はかかりません。",
            pay: "店頭では現金・クレジットカード・電子マネー・QR決済。通信販売はクレジットカードまたは銀行振込（前払い）。", paytime: "店頭分は施術当日、通信販売分は注文時（銀行振込は注文から7日以内）にお支払いいただきます。",
            cancel: "来店予約の変更・キャンセルは前日まで無料です。回数券は有効期限（購入から12ヶ月）内いつでも中途解約でき、利用済み回数を通常料金で精算した残額から解約手数料10%を差し引いて返金します。通信販売の返品は、商品不良の場合を除き、未開封・到着後7日以内に限ります。",
            delivery: "回数券は店頭でお渡しします。店販品の通信販売は、注文から3営業日以内に発送します。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の履歴とご希望内容", "施術カルテ（髪の状態・使用薬剤・施術履歴）", "回数券・定期プランの契約内容"],
            purpose: "ご予約の管理、施術カルテに基づく適切な施術の提供、契約の履行、および新メニュー等のご案内のために利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          esthe: { op: "エステサロン Clair（クレール）", rep: "代表　クレール 太郎（架空）", addr: "〒000-0000 架空県架空市青葉台1-2-3 クレールビル2F（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "reserve@clair-esthe.example.jp", court: "東京地方裁判所",
            service: "エステサロン「Clair」の店舗サイト、体験予約の受付、および回数プラン（特定継続的役務提供）の販売サービス",
            contract: "体験予約は、サロンからの確認連絡をもって成立します。回数プランは、契約書面の交付と内容の説明を受けたうえで、申込書にご署名いただいた時点で契約が成立します。",
            fees: "コース料金は本サイトの料金案内に表示する金額（税込）です。体験価格はお一人様・各コース1回限りです。",
            extra: "施術料金以外に追加料金はかかりません。関連商品をご希望の場合のみ、商品代金が別途かかります。",
            pay: "現金、各種クレジットカード、電子マネー。回数プランは分割払いのご相談も可能です。", paytime: "1回ごとのご利用は施術当日、回数プランは契約時（分割の場合は各回の指定日）にお支払いいただきます。",
            cancel: "回数プランは、契約書面を受け取った日から8日間はクーリング・オフにより無条件で解約でき、お支払い済みの代金は全額返金します。期間経過後もいつでも中途解約でき、利用済み回数を通常料金で精算した残額から解約手数料（残額の10%または2万円のいずれか低い額）を差し引いて返金します。ご予約の変更・キャンセルは前日18時まで無料です。",
            delivery: "契約成立後、ご予約に応じて施術を提供します。施術の提供場所は当サロン店舗です。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の履歴とご希望のコース", "施術カルテ（肌・身体の状態、健康に関する申告内容、施術履歴）", "回数プランの契約内容と消化状況"],
            purpose: "ご予約の管理、安全な施術の提供、契約の履行、およびご利用状況に応じたご案内のために利用します。健康に関する情報は、施術の可否判断と安全確保の目的に限って利用します。",
            delegate: "予約管理および決済処理を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          cafe: { op: "ひだまり珈琲", rep: "店主　日向 透", addr: "〒150-0001 東京都渋谷区神宮前2-14-8 ひだまり横丁 一番奥", tel: "050-0000-0000（架空の番号です）", mail: "contact@hidamari-coffee.example.jp", court: "東京地方裁判所",
            service: "カフェ「ひだまり珈琲」の店舗サイト、席の予約・貸切の受付、コーヒー豆等の通信販売、および豆の定期便サービス",
            contract: "席のご予約・貸切は、店舗からの確定連絡をもって成立します。通信販売は注文確認メールの送信時点で、定期便は申し込み確認の連絡をもって契約が成立します。",
            fees: "店内メニューの価格は本サイトのメニュー表示（税込）によります。通信販売の商品価格は、各商品の申し込みページに表示する金額（税込）です。",
            extra: "通信販売には送料 ¥550（全国一律）がかかります。定期便の送料は商品代金に含みます。",
            pay: "店内では現金・クレジットカード・QR決済。通信販売はクレジットカードまたは銀行振込（前払い）。定期便はクレジットカードのみ。", paytime: "通信販売は注文時（銀行振込は注文から7日以内）、定期便は各回の発送前に決済します。",
            cancel: "通信販売のご注文は発送前まで無料でキャンセルできます。食品の性質上、発送後のお客様都合による返品はお受けできません（不良品は到着後7日以内に交換または返金します）。定期便はいつでも解約でき、次回発送の5日前までの連絡で次回分から停止します。貸切のキャンセル料は、7日前まで無料、3日前まで50%、前日・当日は100%です。",
            delivery: "通信販売の商品は、焙煎後、原則2営業日以内に発送します。定期便は毎月決まった日にお届けします。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約・貸切の内容", "通信販売・定期便の注文内容と配送先住所", "決済に関する情報"],
            purpose: "ご予約の管理、商品の販売・発送、定期便の提供、および季節のお知らせ等のご案内のために利用します。",
            delegate: "商品の配送を配送業者に、決済処理を決済代行会社に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          company: { op: "株式会社あおい製作所", rep: "代表取締役　青井 健一", addr: "〒252-0239 神奈川県相模原市中央区相模原2-14-1", tel: "050-0000-0000（架空の番号です）", mail: "info@aoi-seisakusho.example.jp", court: "横浜地方裁判所",
            service: "株式会社あおい製作所のコーポレートサイト、および見積・試作・製作の申し込み受付サービス",
            contract: "個別の製作については、見積書の条件に対し発注書（注文書）をご発行いただいた時点で契約が成立します。継続取引の場合は、別途締結する基本取引契約が共通条件となります。",
            fees: "製品の価格は品目・仕様・数量により異なるため、個別の見積書に明示します。見積は無料で、有効期限は発行から30日間です。",
            extra: "送料・梱包費は見積書に明示します（見積書に含む場合は、その旨を記載します）。",
            pay: "銀行振込", paytime: "月末締め・翌月末払いを基本とします（初回取引時は別途ご相談のうえ決定します）。",
            cancel: "製作着手前のキャンセルは無料です。着手後は、発生した材料費・加工費の実費を精算させていただきます。仕様変更は変更見積を提示し、ご了承後に反映します。",
            delivery: "納期は発注書に定めます。検査成績書を添付し、指定場所へ納品します。",
            personal: ["担当者の氏名・所属・メールアドレス・電話番号", "見積・発注に関する情報（図面・仕様書・データを含む）", "取引履歴"],
            purpose: "見積の作成、製作・納品、取引の管理のために利用します。お預かりした図面・仕様書・データは、見積と製作以外の目的には利用せず、秘密保持契約（NDA）がある場合はその定めに従います。",
            delegate: "製品の配送を配送業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          dxtaro: { op: "Everyone's合同会社", rep: "個人情報保護管理者　石井 康仁", addr: "〒357-0123 埼玉県飯能市中藤下郷23-21", tel: "050-6881-6160", mail: "admin@agent-partners.space", court: "さいたま地方裁判所",
            service: "DX-taroの各製品（代理店管理システム、見積・請求書システム、DX-taro じぶんでサイト作成）の提供サービス",
            contract: "申し込みフォームの送信と、クレジットカード決済（Stripe）の完了をもって契約が成立します。紹介代理店経由の場合は、申し込み時に入力された代理店番号が紹介元として登録されます。",
            fees: "代理店管理システム 月額 ¥39,800（税別／税込 ¥43,780）、見積・請求書システム 月額 ¥2,500（税別／税込 ¥2,750）。現場写真オプションは +¥2,500（税別）。DX-taro じぶんでサイト作成は近日リリースのため、価格はリリース時に申し込みページで表示します。初期費用はいずれも ¥0 です。",
            extra: "表示料金以外の費用はかかりません。オプションを追加する場合は、申し込み時に金額を明示します。",
            pay: "クレジットカード（Stripe）", paytime: "初回は契約日に決済し、以後は毎月、契約日と同じ日に自動で決済します（前払い）。",
            cancel: "解約の手続きをすると次回の決済が停止し、次回支払日の前日まで利用できます。その時点で契約は終了します。日割りによる返金は行いません。契約終了後、テナントのデータは30日間保持し、その後削除します。",
            delivery: "決済の確認後、ただちにアカウントを発行し、利用を開始できます。",
            personal: ["契約者の氏名・会社名・メールアドレス", "申し込み内容と利用状況", "決済に関する情報（カード情報そのものは決済代行会社が保持し、当方は保持しません）", "AI-DXシステム（AI窓口）の利用に伴うAPIキーの発行情報"],
            purpose: "サービスの提供、料金の請求、サポート対応、およびサービス改善のために利用します。",
            delegate: "ホスティング・データ保管を Render に、決済処理を Stripe に、アクセス解析を Google に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          marche: { op: "そらいろマルシェ実行委員会", rep: "実行委員長（架空の主催者情報です）", addr: "〒000-0000 架空県架空市みどり台0-0-0（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@sorairo-marche.example.jp", court: "東京地方裁判所",
            service: "地域マルシェ「そらいろマルシェ」の公式サイト、出店申し込みおよびワークショップ参加の受付サービス",
            contract: "出店申し込みに対し、実行委員会からの出店確定のご連絡をもって出店契約が成立します。ワークショップの参加は、当日の受付をもって成立します。",
            fees: "出店料は 1区画（2.5m×2.5m）¥3,000、キッチンカー ¥5,000（いずれも税込）です。テント・机の貸し出しは +¥1,000 です。来場者の入場は無料です。",
            extra: "出店料以外の費用はかかりません。貸し出し備品をご希望の場合のみ、備品代が別途かかります。",
            pay: "当日、受付にて現金でお支払いください。領収書を発行します。", paytime: "開催当日の受付時にお支払いいただきます。",
            cancel: "出店のキャンセルは開催3日前まで無料です。それ以降は出店料の50%を申し受けます。荒天により開催を中止した場合は、出店料を全額返金します（中止の判断は前日18時に行い、出店者へご連絡します）。",
            delivery: "出店区画は、開催当日の設営開始時刻（8:30）までにご案内します。",
            personal: ["出店者の屋号・氏名・電話番号・メールアドレス", "出店申し込みの内容（品目・区画の希望）", "ワークショップ参加の申し込み内容"],
            purpose: "出店の管理、開催に関するご連絡、次回開催のご案内のために利用します。",
            delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          clinic: { op: "ひかりクリニック", rep: "院長　高橋 光", addr: "〒350-0043 埼玉県川越市新富町2-14-8（架空の住所です）", tel: "049-000-0000（架空の番号です）", mail: "info@hikari-clinic.example.jp", court: "さいたま地方裁判所",
            service: "クリニック「ひかりクリニック」の公式サイトおよびWEB予約の受付サービス",
            contract: "WEB予約は、クリニックからの予約確定のご連絡をもって成立します。診療そのものは、医療法その他関係法令に基づき提供します。",
            fees: "診療費用は、健康保険法等の定めによる診療報酬によります。自費診療・自費健診の価格は本サイトに表示する金額（税込）です（自費健診：基本コース ¥8,800／しっかりコース ¥16,500）。予防接種の自費分は種類により ¥3,500〜¥16,500（税込）です。",
            extra: "診療費用以外に追加料金はかかりません。診断書等の文書料は、発行時に金額を明示します。",
            pay: "現金、クレジットカード、交通系IC（自動精算機）", paytime: "診療当日のお会計時にお支払いいただきます。",
            cancel: "WEB予約の変更・キャンセルは、予約画面からいつでも可能です。当日のキャンセルは診療時間内にお電話でご連絡ください。キャンセル料はかかりません。",
            delivery: "ご予約の日時に診療を提供します。お薬は原則として院内でお渡しします。",
            personal: ["氏名・生年月日・電話番号・メールアドレス", "ご予約の履歴とご希望内容", "診療録（カルテ）および検査結果", "健康保険証・マイナンバーカードの資格情報"],
            purpose: "ご予約の管理、診療の提供、診療報酬の請求、および健康管理に関するご案内のために利用します。診療に関する情報は、医療の提供に必要な範囲でのみ利用します。",
            delegate: "WEB予約システムおよび電子カルテの運用を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供し、適切な監督を行います。" },
          ryokan: { op: "料亭旅館 月待庵", rep: "支配人（架空の情報です）", addr: "〒399-0000 長野県大町市 月待温泉 1234-5（架空の住所です）", tel: "0261-00-0000（架空の番号です）", mail: "reserve@tsukimachi-an.example.jp", court: "長野地方裁判所",
            service: "料亭旅館「月待庵」の公式サイトおよび宿泊・料亭の予約受付サービス",
            contract: "宿泊予約は、予約リクエストに対し当館からの空室確認・確定のご連絡をもって成立します。",
            fees: "宿泊料金はプランごとに本サイトのプラン・料金に表示する金額（税込・お一人様あたり）です。入湯税150円が別途かかります。貸切風呂は1回50分 ¥2,200（税込）です（公式サイト予約特典で1回無料）。",
            extra: "表示料金以外の費用はかかりません。お飲み物・追加のお料理をご注文の場合は、その代金が別途かかります。",
            pay: "現金、各種クレジットカード、電子マネー", paytime: "ご宿泊当日、チェックアウトまでにお支払いください。",
            cancel: "キャンセル料は、7日前〜前日が宿泊料金の20%、当日が80%、無連絡不泊が100%です。",
            delivery: "ご予約の宿泊日に、客室・お食事・温泉を提供します。チェックインは15:00からです。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（宿泊日・プラン・人数・夕食の開始時間）", "アレルギー・苦手な食材に関するご申告内容"],
            purpose: "ご予約の管理、宿泊・お食事の提供、および季節のご案内のために利用します。アレルギーに関する情報は、お食事の安全な提供の目的に限って利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          ryotei: { op: "料亭 松廼家", rep: "四代目主人（架空の情報です）", addr: "石川県金沢市主計町（浅野川のほとり・架空の店舗情報です）", tel: "076-000-0000（架空の番号です）", mail: "reserve@matsunoya.example.jp", court: "金沢地方裁判所",
            service: "料亭「松廼家」の公式サイトおよび会席・ご宴席の予約受付サービス",
            contract: "ご予約は、店舗からの確認のご連絡をもって成立します。季節の特別会席は三日前までのご予約制です。",
            fees: "コース料金は本サイトに表示する金額（税込／お一人様）です。夜会席 松 ¥19,800／竹 ¥14,300／梅 ¥11,000、昼会席 梅 ¥4,400／竹 ¥6,600／松 ¥8,800。室料はお部屋により異なります（松の間 ¥11,000／竹の間 ¥5,500／梅の間 無料）。夜の部は別途サービス料10%を頂戴いたします。",
            extra: "お飲み物代は別途かかります。ご宴席の飲み放題プランはご宴席プラン（10名様以上）でのみご用意しています。",
            pay: "現金、各種クレジットカード", paytime: "ご利用当日、お食事の後にお支払いください。",
            cancel: "ご予約の変更・キャンセルは前日までにご連絡ください。ご宴席（大人数）の場合は、別途ご案内する条件によります。",
            delivery: "ご予約の日時に、個室にて会席料理を提供します。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（日時・人数・コース・お部屋のご希望）", "アレルギー・苦手な食材に関するご申告内容"],
            purpose: "ご予約の管理、お食事の提供、および季節の献立のご案内のために利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          french: { op: "メゾン・オベール", rep: "シェフ　大場 恒一", addr: "東京都港区南青山（架空の店舗情報です）", tel: "03-5772-0000（架空の番号です）", mail: "reserve@maison-aubert.example.jp", court: "東京地方裁判所",
            service: "フレンチレストラン「メゾン・オベール」の公式サイトおよびコース予約の受付サービス",
            contract: "ご予約は、店舗からの確認のご連絡をもって成立します。シェフズテーブル「プレステージ」は、ご相談のうえ内容を確定してから成立します。",
            fees: "コース料金は本サイトに表示する金額（税込）です。ランチコース「セゾン」¥6,800、ディナーコース「オベール」¥16,500、シェフズテーブル「プレステージ」¥24,000。別途サービス料10%を頂戴いたします。",
            extra: "お飲み物代は別途かかります。ワインペアリング（5杯）¥9,800、ノンアルコールペアリング（5杯）¥5,500 です。",
            pay: "現金、各種クレジットカード", paytime: "ご利用当日、お食事の後にお支払いください。",
            cancel: "ご予約の変更・キャンセルは前日までにご連絡ください。当日のキャンセルは、コース料金の全額を申し受ける場合があります。",
            delivery: "ご予約の日時に、コース料理を提供します。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（日時・人数・コース）", "アレルギー・苦手食材に関するご申告内容", "記念日等のご要望内容"],
            purpose: "ご予約の管理、お食事の提供、および季節のコースのご案内のために利用します。アレルギーに関する情報は、安全な提供の目的に限って利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          diner: { op: "SUNNY SIDE DINER", rep: "店長　佐藤 陽介", addr: "〒155-0031 東京都世田谷区北沢2-14-8 サニーサイドビル1F（架空の店舗情報です）", tel: "03-0000-0000（架空の番号です）", mail: "reserve@sunnyside-diner.example.jp", court: "東京地方裁判所",
            service: "アメリカンダイナー「SUNNY SIDE DINER」の公式サイト、席の予約・貸切およびテイクアウトの受付サービス",
            contract: "席のご予約は、店舗からの返信をもって成立します。貸切は、人数と内容の確定をもって成立します。テイクアウトは、注文の受付確認をもって売買契約が成立します。",
            fees: "メニューの価格は本サイトの表示（税込）によります。貸切は2時間・お一人様 ¥4,500コース〜です。セット割引（バーガー＋ドリンク ¥150引き／＋シェイク ¥250引き）があります。",
            extra: "表示価格以外の費用はかかりません。",
            pay: "現金、各種クレジットカード、電子マネー、QRコード決済", paytime: "店内でのご利用はお食事の後、テイクアウトはお受け取り時にお支払いください。",
            cancel: "ご予約の変更・キャンセルは前日までにご連絡ください。貸切の場合は、人数の確定を3日前までにお願いします。テイクアウトのご注文は、調理開始前まで無料でキャンセルできます。",
            delivery: "テイクアウトの商品は、ご注文から店頭でお渡しします。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約・貸切の内容", "テイクアウトの注文内容"],
            purpose: "ご予約の管理、商品の販売・お渡し、および新メニュー等のご案内のために利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          verde: { op: "トラットリア・ヴェルデ", rep: "シェフ　高橋 健一", addr: "〒154-0004 東京都世田谷区太子堂2-14-3 路地奥（架空の店舗情報です）", tel: "03-0000-0000（架空の番号です）", mail: "reserve@trattoria-verde.example.jp", court: "東京地方裁判所",
            service: "イタリアン「トラットリア・ヴェルデ」の公式サイトおよび席・コースの予約受付サービス",
            contract: "ご予約は、店舗からの確認のご連絡をもって成立します。コースは2名様から、前日までのご予約制です。",
            fees: "メニュー・コースの価格は本サイトの表示（税込）によります。ヴェルデコース ¥4,800、シェフおまかせコース ¥6,800、忘年会・貸切プラン ¥6,500（いずれもお一人様）です。",
            extra: "お飲み物代は別途かかります。ペアリングワイン3杯は +¥2,500 です。",
            pay: "現金、各種クレジットカード、交通系IC、PayPay", paytime: "ご利用当日、お食事の後にお支払いください。",
            cancel: "ご予約の変更・キャンセルは前日までにご連絡ください。貸切の場合は、人数の確定を3日前までにお願いします。",
            delivery: "ご予約の日時に、席とお食事を提供します。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（日時・人数・コース）", "アレルギー・苦手な食材に関するご申告内容"],
            purpose: "ご予約の管理、お食事の提供、および季節メニューのご案内のために利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          homura: { op: "炭火酒場 ほむら", rep: "店主（架空の情報です）", addr: "〒160-0022 東京都新宿区新宿3-00-0 ほむらビル1F（架空の店舗情報です）", tel: "03-0000-0000（架空の番号です）", mail: "info@homura-demo.example", court: "東京地方裁判所",
            service: "居酒屋「炭火酒場 ほむら」の公式サイトおよび席・コース・貸切の予約受付サービス",
            contract: "ご予約は、店舗からの確認をもって成立します。貸切は、人数と内容の確定をもって成立します。",
            fees: "お品書きの価格は本サイトの表示（税込）によります。コースは 灯 ¥4,500／焔 ¥6,000／炭 ¥8,000（いずれもお一人様）。飲み放題はコースご注文の方のみ、2時間制で +¥2,000（地酒付きは +¥500）です。",
            extra: "表示価格以外の費用はかかりません。",
            pay: "現金、各種クレジットカード、交通系IC・QR決済", paytime: "ご利用当日、お食事の後にお支払いください。",
            cancel: "人数変更は前日まで、キャンセルは3日前まで無料です。それ以降はキャンセル料を頂戴する場合があります。",
            delivery: "ご予約の日時に、席とお食事を提供します。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（日時・人数・お席とコースのご希望）", "苦手な食材・アレルギーに関するご申告内容"],
            purpose: "ご予約の管理、お食事の提供、および季節のお品書きのご案内のために利用します。20歳未満の方への酒類の提供はいたしません。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          luce: { op: "オステリア・ルーチェ", rep: "シェフ　青木 光", addr: "〒158-0082 東京都世田谷区等々力0-00-0 ルーチェビル1F（架空の店舗情報です）", tel: "03-0000-0000（架空の番号です）", mail: "info@luce-demo.example", court: "東京地方裁判所",
            service: "イタリアン「オステリア・ルーチェ」の公式サイトおよび席・コース・貸切の予約受付サービス",
            contract: "ご予約は、店舗からの確認をもって成立します。貸切は、人数と内容の確定をもって成立します。",
            fees: "メニュー・コースの価格は本サイトの表示（税込）によります。ランチコース ¥2,800、ルーチェコース ¥5,500、シェフおまかせコース ¥8,500（いずれもお一人様）。パーティープランはお料理 ¥4,500〜／飲み放題（2時間）+¥2,500 です。",
            extra: "お飲み物代は別途かかります。ワインペアリングはコースにより +¥3,500〜¥4,500 です。ピッツァのテイクアウトは箱代 ¥100 がかかります。",
            pay: "現金、各種クレジットカード、電子マネー", paytime: "ご利用当日、お食事の後にお支払いください。",
            cancel: "人数変更は前日まで、キャンセルは3日前まで無料です。",
            delivery: "ご予約の日時に、席とお食事を提供します。ピッツァのテイクアウトは店頭でお渡しします。",
            personal: ["氏名・電話番号・メールアドレス", "ご予約の内容（日時・人数・お席とコースのご希望）", "苦手な食材・アレルギーに関するご申告内容"],
            purpose: "ご予約の管理、お食事の提供、および季節メニューのご案内のために利用します。",
            delegate: "予約管理システムの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" }
,
          dayservice: { op: "デイサービス ひだまりの家", rep: "管理者　山田 美咲", addr: "〒277-0005 千葉県柏市柏2-14-8", tel: "04-0000-3456（架空の番号です）", mail: "contact@hidamari-day.example.jp", court: "千葉地方裁判所",
            service: "デイサービス（通所介護）「ひだまりの家」の施設サイト、見学・無料体験およびご利用の申し込み受付サービス",
            contract: "見学・無料体験は、施設からの確定連絡をもって成立します。通所介護のご利用は、重要事項の説明と契約書へのご署名、担当ケアマネジャーのケアプランへの組み入れをもって成立します。",
            fees: "介護保険を利用した場合の自己負担額は、負担割合（1割〜3割）と介護度により異なります。1割負担の場合の目安は、要介護1で1日 約1,348円（基本料金・入浴介助加算・昼食おやつ代を含む）です。各種加算の有無により金額は変わります。",
            extra: "昼食・おやつ代は1日 650円（介護保険外の実費）です。おむつ代は施設のものを使用した場合 1枚 120円。レクリエーション材料費は原則無料です。",
            pay: "口座振替（毎月27日）または銀行振込", paytime: "ご利用月の翌月に、口座振替またはお振り込みでお支払いいただきます。",
            cancel: "ご利用のキャンセルは前日17時までのご連絡で無料です。当日キャンセルは食費650円のみご負担いただきます。ご契約の解約は、担当ケアマネジャーへのご連絡をもって手続きを進めます。",
            delivery: "ご契約の利用曜日に、送迎・入浴・食事・機能訓練等のサービスを提供します。サービス提供時間は 9:15〜16:30 です。",
            personal: ["氏名・住所・電話番号・メールアドレス", "介護保険被保険者証の情報と介護度", "ご利用の履歴と健康状態・服薬に関する情報", "ご家族・担当ケアマネジャーの連絡先"],
            purpose: "見学・体験のご案内、ご利用の管理、介護サービスの提供、介護報酬の請求、およびご家族・ケアマネジャーとの連携のために利用します。",
            delegate: "介護報酬の請求事務を請求代行事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          carehome: { op: "社会福祉法人あおぞら会 ケアホーム あおぞら苑", rep: "施設長　青山 恵子", addr: "〒000-0000 架空県架空市青空町1-2-3（架空の住所です）", tel: "0120-000-000（架空の番号です）", mail: "info@aozora-en.example.jp", court: "東京地方裁判所",
            service: "介護施設「ケアホーム あおぞら苑」の施設サイト、見学・相談の予約、入居申し込みおよびデイサービスの無料体験の受付サービス",
            contract: "見学・相談の予約は、施設からの確定連絡をもって成立します。入居は、入居判定会議での決定と、重要事項の説明を受けたうえでの契約書へのご署名をもって成立します。",
            fees: "特別養護老人ホームの利用料は、介護保険の自己負担分（負担割合による）に、居住費・食費・日常生活費を加えた金額です。デイサービスは介護度と負担割合により異なります。具体的な金額は、入居・ご利用のご案内時に個別に明示します。",
            extra: "理美容代、おむつ代、医療費などは実費です。金額は事前にご案内します。",
            pay: "口座振替または銀行振込", paytime: "ご利用月の翌月に、口座振替またはお振り込みでお支払いいただきます。",
            cancel: "見学・相談の予約変更は随時可能です。入居契約の解約は、契約書に定める予告期間をもって申し出るものとします。デイサービスの当日キャンセルは、食費のみご負担いただく場合があります。",
            delivery: "入居の方には24時間体制で介護・看護サービスを提供します。デイサービスはご契約の利用曜日（9:30〜16:15）に提供します。",
            personal: ["氏名・住所・電話番号・メールアドレス", "介護保険被保険者証の情報と介護度", "健康状態・診療に関する情報と主治医の意見書", "ご家族の連絡先と入居申し込みの内容"],
            purpose: "見学・入居のご案内、介護・看護サービスの提供、介護報酬の請求、およびご家族との連携のために利用します。診療に関する情報は、介護・医療の提供に必要な範囲でのみ利用します。",
            delegate: "介護報酬の請求事務および給食業務の一部を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供し、適切な監督を行います。" },
          transport: { op: "あおぞらエクスプレス株式会社", rep: "代表取締役（架空の情報です）", addr: "〒332-0017 埼玉県川口市栄町3-1-1（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@aozora-express.example.jp", court: "さいたま地方裁判所",
            service: "総合物流・運送会社「あおぞらエクスプレス」のコーポレートサイト、および輸送・保管のお見積もり受付サービス",
            contract: "個別の輸送については、お見積もりの条件に対し発注のご連絡をいただいた時点で運送契約が成立します。継続取引の場合は、別途締結する基本取引契約が共通条件となります。運送約款は標準貨物自動車運送事業運送約款によります。",
            fees: "運賃は「車種 × 距離」が基本です。チャーター便の目安（税別）は、2t車 〜100km ¥36,000、4t車 〜100km ¥49,000、10t車 〜100km ¥76,000、冷蔵・冷凍車（4t）〜100km ¥59,000 です。倉庫保管料は常温 ¥4,500／坪・月〜です。正式な金額は個別のお見積もりに明示します。",
            extra: "高速道路料金・フェリー料金は実費を別途申し受けます。積み降ろしの待機が2時間を超える場合は、別途待機料（30分ごとに ¥2,500〜）が発生します。",
            pay: "銀行振込（請求書払い）", paytime: "月末締め・翌月末払いを基本とします。",
            cancel: "集荷前日の営業時間内までのキャンセルは無料です。当日のキャンセルは、配車状況により実費を申し受ける場合があります。",
            delivery: "指定日時に集荷し、運送契約に定める日時に納品します。輸送中はGPSによる位置確認が可能です。",
            personal: ["担当者の氏名・所属・メールアドレス・電話番号", "お見積もり・発注に関する情報（荷物の内容・配送先を含む）", "取引履歴"],
            purpose: "お見積もりの作成、輸送・保管の提供、取引の管理のために利用します。",
            delegate: "一部路線の運行を協力会社に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          grouphome: { op: "グループホーム さくら庵", rep: "管理者（架空の情報です）", addr: "〒338-0837 埼玉県さいたま市桜区田島5-12-8", tel: "050-0000-0000（架空の番号です）", mail: "info@sakura-an.example.jp", court: "さいたま地方裁判所",
            service: "認知症対応型グループホーム「さくら庵」の施設サイト、見学・体験入居および入居相談の受付サービス",
            contract: "見学・体験入居は、施設からの確定連絡をもって成立します。入居は、重要事項の説明を受けたうえで、入居契約書にご署名いただいた時点で成立します。",
            fees: "月額の目安は約17万円です。内訳は、家賃・食費・光熱費等の実費と、介護保険の自己負担分（負担割合による）です。具体的な金額は、料金のご案内と契約時に明示します。",
            extra: "理美容代、おむつ代、医療費、個人の嗜好品などは実費です。金額は事前にご案内します。",
            pay: "口座振替または銀行振込", paytime: "当月分を毎月末日までにお支払いいただきます。",
            cancel: "見学・体験入居の変更は随時可能です。入居契約の解約は、契約書に定める予告期間（30日）をもって申し出るものとします。退去時の原状回復は、通常の使用による損耗を除き、契約書の定めによります。",
            delivery: "入居後は24時間体制で共同生活の支援を提供します。夜間も各ユニットにスタッフが常駐します。",
            personal: ["氏名・住所・電話番号・メールアドレス", "介護保険被保険者証の情報と介護度", "認知症の診断書および健康状態に関する情報", "ご家族の連絡先と入居申し込みの内容"],
            purpose: "見学・入居のご案内、共同生活支援の提供、介護報酬の請求、およびご家族・協力医療機関との連携のために利用します。",
            delegate: "介護報酬の請求事務を請求代行事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          dental: { op: "さくら歯科クリニック", rep: "院長　佐倉 美咲", addr: "〒190-0012 東京都立川市曙町2-1-3（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@sakura-dental.example.jp", court: "東京地方裁判所立川支部",
            service: "歯科医院「さくら歯科クリニック」の公式サイトおよびWEB予約の受付サービス",
            contract: "WEB予約は、医院からの確認連絡をもって成立します。自費診療は、見積書の提示と同意書へのご署名をもって契約が成立します。診療そのものは、医療法その他関係法令に基づき提供します。",
            fees: "保険診療は全国一律の診療報酬に基づきます。自費診療の目安（税込）は、エアフロー ¥11,000、オフィスホワイトニング ¥27,500、セラミッククラウン ¥88,000〜、マウスピース矯正（全体）¥770,000〜、インプラント（1本）¥440,000〜 です。治療前に必ず見積書を提示します。",
            extra: "診療費用以外に追加料金はかかりません。自費診療の保証条件は、治療ごとに見積書と同意書に明示します。",
            pay: "現金、クレジットカード、デンタルローン（分割）", paytime: "保険診療分は診療当日のお会計時、自費診療分は見積書に定める時期にお支払いいただきます。",
            cancel: "WEB予約の変更・キャンセルは、予約画面またはお電話でいつでも可能です。キャンセル料はかかりません。自費診療の解約条件は、同意書の定めによります。",
            delivery: "ご予約の日時に診療を提供します。",
            personal: ["氏名・生年月日・電話番号・メールアドレス", "ご予約の履歴とご希望内容", "診療録（カルテ）およびレントゲン・CT等の検査画像", "健康保険証・マイナンバーカードの資格情報"],
            purpose: "ご予約の管理、診療の提供、診療報酬の請求、および定期検診のご案内のために利用します。診療に関する情報は、医療の提供に必要な範囲でのみ利用します。",
            delegate: "WEB予約システムおよび電子カルテの運用を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供し、適切な監督を行います。" },
          market: { op: "まるごと市場 ひだまり", rep: "店長（架空の情報です）", addr: "〒000-0000 ひだまり県ひだまり市中央1-2-3（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@marugoto-hidamari.example.jp", court: "東京地方裁判所",
            service: "スーパーマーケット「まるごと市場 ひだまり」の店舗サイト、本日の特売・クーポンの配信、およびプッシュ通知の登録受付サービス",
            contract: "クーポンは、受け取り画面（クーポン番号）の表示をもって発行されます。宅配・ネット注文は、店舗からの受付確認の連絡をもって売買契約が成立します。",
            fees: "商品価格は店頭表示および本サイトの特売表示（本体価格）によります。クーポンの発行・利用は無料です。",
            extra: "宅配サービスには配達料がかかる場合があります。金額は注文時に明示します。",
            pay: "現金、クレジットカード、電子マネー、QR決済（宅配は受取時のお支払いも可）", paytime: "店頭でのお買い物はお会計時、宅配は商品の受取時にお支払いいただきます。",
            cancel: "クーポンは有効期限（発行当日の22:00）をもって失効します。割引クーポン同士の併用はできません。宅配・ネット注文のキャンセルは、配達・受け渡しの前まで無料です。食品の性質上、お渡し後の返品は、不良品の場合を除きお受けできません。",
            delivery: "宅配サービスは当日17時までの受付分を当日お届けします。ネット注文は店頭でお渡しします。",
            personal: ["プッシュ通知の登録情報（端末の通知トークン）", "クーポンの受け取り・利用履歴", "宅配・ネット注文の注文内容と配送先住所・電話番号"],
            purpose: "クーポンの発行・管理、特売・クーポンのお知らせ通知の配信、宅配・ネット注文の販売・配送のために利用します。",
            delegate: "プッシュ通知の配信および宅配の一部を外部事業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          roadside: { op: "道の駅 もみじ谷", rep: "駅長（架空の情報です）", addr: "〒408-0000 山梨県北杜市高根町もみじ谷1234-56（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@momijidani.example.jp", court: "甲府地方裁判所", service: "道の駅「もみじ谷」の施設サイト、体験プログラムの予約受付、および特産品の発送相談の受付サービス", contract: "体験プログラムは、駅からの確定連絡をもって予約が成立します。特産品の発送は、注文内容と送料の確認連絡をもって売買契約が成立します。", fees: "体験の参加費はプログラムごとに表示する金額（税込）です（収穫体験 ¥500／人、そば打ち体験 ¥2,200／人、季節のジャム作り ¥1,600／人、棚田ガイドウォークは無料）。特産品の価格は店頭表示および特産品ページの表示（税込）によります。谷の恵みギフトセット ¥3,500 です。", extra: "特産品の発送には送料が別途かかります（金額は注文確認時に明示します）。体験参加費に追加料金はかかりません。", pay: "店頭では現金・各種キャッシュレス。体験参加費は当日、受付でお支払いください。発送分は銀行振込（前払い）または代金引換です。", paytime: "体験参加費は当日、特産品の発送分は発送前（代金引換の場合は受取時）にお支払いいただきます。", cancel: "体験の変更・キャンセルは前日までにご連絡ください。雨天により駅が中止した場合は参加費はかかりません。特産品の発送注文は、発送前まで無料でキャンセルできます。", delivery: "特産品は、ご注文確認後、原則3営業日以内に発送します。", personal: ["氏名・電話番号・メールアドレス", "体験のご予約内容（希望日・人数）", "発送のご相談内容と配送先住所"], purpose: "体験のご予約管理、特産品の販売・発送、お問い合わせへの回答のために利用します。", delegate: "特産品の配送を配送業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          estate: { op: "すまいる不動産株式会社（すまいる不動産）", rep: "代表取締役　高橋 一郎（架空の情報です）", addr: "〒330-0854 埼玉県さいたま市大宮区桜木町2-15-8 すまいるビル1F（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@sumairu-estate.example.jp", court: "さいたま地方裁判所", service: "不動産仲介会社「すまいる不動産」の店舗サイト、賃貸・売買物件の検索、および内見・売却査定の申し込み受付サービス", contract: "賃貸・売買の媒介契約は、宅地建物取引業法に基づく媒介契約書の締結をもって成立します。内見のご予約は、店舗からの確定連絡をもって成立します。", fees: "仲介手数料は、宅地建物取引業法に定める上限の範囲内で申し受けます（当店では最大で通常の半額を目安にご案内しています）。賃貸の場合は借賃の1ヶ月分（税別）、売買の場合は売買価格に応じた法定上限額が目安です。具体的な金額は媒介契約時に明示します。", extra: "売却査定は無料です。物件の価格・賃料は、各物件ページの表示によります。", pay: "現金または銀行振込", paytime: "仲介手数料は、媒介契約書および売買契約書・賃貸借契約書に定める時期にお支払いいただきます。", cancel: "内見のご予約の変更・キャンセルはいつでも可能です。キャンセル料はかかりません。媒介契約の解約は、媒介契約書の定めにより書面で申し出るものとします。", delivery: "売買物件は、決済完了後に鍵をお引き渡しします。賃貸物件は、契約開始日に鍵をお渡しします。", personal: ["氏名・電話番号・メールアドレス", "物件の検索条件・内見のご希望内容", "売却査定の対象物件に関する情報"], purpose: "物件のご紹介、内見のご案内、媒介業務の遂行、売却査定のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          usedcar: { op: "ドライブ工房株式会社（オートガレージ ドライブ工房）", rep: "代表取締役　工藤 大輔（架空の情報です）", addr: "〒370-1201 群馬県高崎市倉賀野町1234-5（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@drive-kobo.example.jp", court: "前橋地方裁判所", service: "中古車販売店「オートガレージ ドライブ工房」の店舗サイト、在庫車両の掲載、および買取査定・車検・来店予約の申し込み受付サービス", contract: "売買契約は、注文書・売買契約書の締結をもって成立します。在庫確認・来店予約・査定のご予約は、店舗からの確定連絡をもって成立します。", fees: "掲載価格はすべて支払総額（税込）表示です。保証プランは、あんしん1年 ¥33,000／あんしん2年 ¥55,000／まるごと3年 ¥88,000 です。車検の基本整備料は軽自動車 ¥16,500からです。", extra: "古物商許可：群馬県公安委員会 第421090123456号（架空の番号です）。県外納車の陸送費は実費を申し受けます。", pay: "現金、銀行振込、または提携オートローン", paytime: "売買代金は売買契約書に定める時期（原則として納車まで）にお支払いいただきます。買取代金は、原則として翌営業日にご指定口座へ振り込みます。", cancel: "在庫確認・来店予約・査定のキャンセルは無料です。売買契約締結後のキャンセルは、売買契約書の定めによります。", delivery: "店頭での引き渡しが原則です。群馬県内・埼玉県北部は自社便、県外は陸送（実費）でお届けできます。", personal: ["氏名・メールアドレス", "お問い合わせ・査定の内容（車種・年式・走行距離）", "来店予約のご希望日時"], purpose: "在庫のご案内、買取査定、車検・整備のご相談、売買契約の手続きのために利用します。", delegate: "県外への納車にあたり、陸送を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          bankin: { op: "鈑金工房 玄火（げんか）", rep: "代表　久保田 玄一（架空の情報です）", addr: "〒332-0031 埼玉県川口市青木3-8-21（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@genka.example.jp", court: "さいたま地方裁判所", service: "板金塗装工場「鈑金工房 玄火」の店舗サイト、および写真による見積もり相談の受付サービス", contract: "修理は、確定見積もりへのご承諾と車両の入庫をもって成立します。写真による概算見積もりは、それ自体では契約の成立を意味しません。", fees: "料金の目安（税別）：小キズ・小さなヘコミ ¥16,500〜、バンパー修理・塗装 ¥27,500〜、ドア1枚 板金＋塗装 ¥55,000〜、フェンダー／クォーター板金塗装 ¥66,000〜、全塗装 ¥440,000〜、フレーム修正 ¥110,000〜。見積もりは無料です。実際の金額は写真見積もりまたは現車確認のうえで確定します。", extra: "代車は無料です（要予約）。部品交換が必要な場合は、純正・リビルト・中古部品の選択肢とそれぞれの金額を提示します。", pay: "現金、銀行振込、各種クレジットカード", paytime: "修理代金は、納車時にお支払いいただきます。", cancel: "入庫予約の変更・キャンセルは無料です。作業開始後のキャンセルは、実施済みの作業分の実費を申し受けます。", delivery: "修理完了後、磨き・洗車・室内清掃をして店頭でお引き渡しします。修理箇所には1年間の仕上がり保証がつきます。", personal: ["氏名・メールアドレス", "車種・年式と修理したい箇所", "傷の写真とご相談内容"], purpose: "見積もりの算出、修理の進捗連絡、納車のご案内のために利用します。", delegate: "部品の発注・配送等を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          tuning: { op: "GARAGE APEX（ガレージ・エイペックス）", rep: "代表　高橋 健太（架空の情報です）", addr: "〒260-0013 千葉県千葉市中央区中央3-8-14 APEXビル1F（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@garage-apex.example.jp", court: "千葉地方裁判所", service: "チューニングショップ「GARAGE APEX」の店舗サイト、パーツ販売、および作業相談・走行会申込みの受付サービス", contract: "作業は、見積書へのご承諾をもって成立します。走行会への参加は、申込内容に対する店舗からの確定連絡をもって成立します。", fees: "料金の目安（税込・工賃込み）：シャシダイ パワー測定 ¥11,000〜、ECU現車合わせセッティング ¥88,000〜、4輪アライメント調整 ¥22,000〜、車高調取付（工賃のみ）¥33,000〜、ターボキット取付・セッティング ¥330,000〜、エンジンオーバーホール ¥440,000〜（部品代別）。見積もりは無料です。", extra: "持ち込みパーツの取付も相談可能です（車検不適合品は不可）。取付まで当店で行う場合は工賃10%OFFです。", pay: "現金、クレジットカード、分割（要審査）", paytime: "作業代金は納車時にお支払いいただきます。パーツ通販は発送前のお支払いです。", cancel: "作業予約・走行会申込みの変更・キャンセルは、実施前日までにご連絡ください。オーダーパーツ発注後のキャンセルは、実費を申し受けます。", delivery: "作業完了後、データシートと交換した旧部品をお渡しして納車します。パーツ通販は、ご注文確認後、原則3営業日以内に発送します。", personal: ["氏名・メールアドレス", "車種・年式と現在の仕様", "ご相談内容・走行会の申込内容"], purpose: "見積もりの作成、作業の進捗連絡、パーツの発送、走行会の運営のために利用します。", delegate: "パーツの配送を配送業者に委託します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          bicycle: { op: "ペダル工房 SETAGAYA", rep: "店主　佐藤 健一（架空の情報です）", addr: "〒154-0024 東京都世田谷区三軒茶屋2-14-8（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@pedal-kobo-setagaya.example.jp", court: "東京地方裁判所", service: "自転車販売店「ペダル工房 SETAGAYA」の店舗サイト、および購入・修理・試乗の相談受付サービス", contract: "自転車の売買は、店頭でのご注文の確定をもって成立します。修理は、お見積もりへのご承諾と車両のお預かりをもって成立します。", fees: "修理料金の目安（税込）：パンク修理 ¥1,100〜、チューブ交換 ¥2,750〜、タイヤ交換（1本・タイヤ代別）¥1,650〜、チェーン交換 ¥4,400〜、安全点検 ¥2,200、オーバーホール ¥16,500〜、電動アシスト バッテリー診断 ¥1,100。自転車本体の価格は、各車両の表示（税込）によります。", extra: "部品代が別途かかる場合は、作業前に必ずお見積もりします。購入後の初回点検（1か月）は無料、防犯登録は ¥600 です。", pay: "現金、クレジットカード、電子マネー、QR決済", paytime: "店頭にて、ご購入・修理のお渡し時にお支払いいただきます。", cancel: "修理のご依頼のキャンセルは、作業開始前まで無料です。作業開始後は、実施済みの作業分の実費を申し受けます。", delivery: "店頭での引き渡しが原則です。修理は内容により当日〜数日でお返しします（パンク修理は当日お渡しが基本です）。", personal: ["氏名・メールアドレス", "ご用件と内容（車種・修理したい自転車の状態など）"], purpose: "在庫のご案内、修理・点検のご相談対応、試乗のご案内のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          yaoya: { op: "八百屋 まる八", rep: "店主　丸山 八郎（架空の情報です）", addr: "〒166-0004 東京都杉並区阿佐谷南1丁目（パールセンター商店街内・架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@maruhachi-yaoya.example.jp", court: "東京地方裁判所", service: "八百屋「まる八」の店舗サイト、および配達・贈答の注文受付サービス", contract: "配達のご注文は、店舗からの確定連絡をもって成立します。贈答・箱詰めは、内容と金額の確認連絡をもって成立します。", fees: "商品の価格は、店頭表示および本サイトの表示（税込）によります。配達料は、お買い上げ ¥2,000以上で無料、未満の場合は ¥200 です。", extra: "贈答用の箱詰め・熨斗も承ります。飲食店さま向けの業務用配達（朝の仕入れ便）もご相談ください。", pay: "店頭・配達時の現金、または各種キャッシュレス決済", paytime: "店頭ではお買い上げ時、配達ではお届け時にお支払いいただきます。", cancel: "配達のご注文の変更・キャンセルは、お届け当日の15:00まで無料です。生鮮品のため、お届け後の返品は、傷みなどの不良品を除きお受けできません。", delivery: "当日配達は15:00までのご注文分を、17:00〜19:00の便でお届けします。留守の場合は保冷バッグでの置き配も可能です。", personal: ["氏名・メールアドレス", "ご注文・ご相談の内容と配達先"], purpose: "ご注文の受付・配達、お問い合わせへの回答のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          ramen: { op: "麺屋 たまき", rep: "店主　玉木 一郎", addr: "〒164-0001 東京都中野区中野5丁目12-8", tel: "050-0000-0000（架空の番号です）", mail: "info@menya-tamaki.example.jp", court: "東京地方裁判所", service: "ラーメン店「麺屋 たまき」の店舗サイト、および貸切・取材等のお問い合わせ受付サービス", contract: "貸切は、人数と内容の確定をもって成立します。お問い合わせへの回答そのものは、契約の成立を意味しません。", fees: "メニューの価格は本サイトの表示（税込）によります。特製醤油らぁ麺 ¥1,150、濃厚豚骨らぁ麺 ¥950、濃厚魚介つけ麺 ¥1,000、冬季限定「辛味噌らぁ麺」¥1,050 などです。", extra: "大盛り +¥100、替え玉 +¥150 です。表示価格以外の費用はかかりません。", pay: "現金、交通系IC、各種QR決済（券売機制）", paytime: "ご注文時（食券のご購入時）にお支払いいただきます。", cancel: "貸切の変更・キャンセルは3日前までにご連絡ください。食券の払い戻しは、提供前まで可能です。", delivery: "ご注文の品は、カウンター席で提供します。", personal: ["氏名・メールアドレス", "お問い合わせの内容", "貸切・取材のご相談内容"], purpose: "お問い合わせへの回答、貸切・取材のご相談対応のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          sushi: { op: "鮨 魚辰（すし うおたつ）", rep: "二代目 大将（架空の情報です）", addr: "〒124-0012 東京都葛飾区立石3-12-8（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@uotatsu.example.jp", court: "東京地方裁判所", service: "寿司店「鮨 魚辰」の店舗サイト、およびご予約・お問い合わせの受付サービス", contract: "ご予約は、店舗からの返信メールをもって確定します。特上おまかせ「松」は、前日までのご予約制です。", fees: "おまかせコース（税込・1名様）：梅 ¥6,000／竹 ¥8,500／特上「松」¥12,000。ランチは ¥1,200〜、握りは1貫 ¥200〜です（いずれも税込）。日本酒は1合 ¥700〜です。", extra: "貸切は8名様から承ります。お子様向け「お子様にぎり ¥1,800」もあります。", pay: "現金、各種クレジットカード、PayPay", paytime: "店頭にて、ご飲食後にお支払いいただきます。", cancel: "ご予約の変更・キャンセルは、前日までにご連絡ください。当日キャンセルは、コース料金の50%を申し受けます。", delivery: "お食事は店内で提供します。持ち帰り（ちらし・握り盛り合わせ）は、前日までのご予約でご用意します。", personal: ["氏名・メールアドレス", "ご希望日時・人数・コース", "ご要望・苦手な魚・アレルギーなど"], purpose: "ご予約の管理、お問い合わせへの回答のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          soba: { op: "手打ちそば 玄庵（げんあん）", rep: "店主（架空の情報です）", addr: "〒390-0874 長野県松本市大手2-5-14（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "info@genan-soba.example.jp", court: "長野地方裁判所", service: "手打ちそば店「玄庵」の店舗サイト、およびご予約・お問い合わせの受付サービス", contract: "玄庵御膳・年越しそば等のご予約は、店舗からの確定連絡をもって成立します。", fees: "お品書きの価格は税込表示です。せいろそば ¥850、ざるそば ¥880、天ざる膳 ¥1,650、鴨せいろ ¥1,450、玄庵御膳 ¥2,600（要予約）、年越しそば 生そば二人前（つゆ付き）¥1,900 です。", extra: "そばはその日の分だけ打つため、売り切れ次第閉店となります。大盛りは +¥250、そば湯は無料です。", pay: "現金、各種クレジットカード、交通系IC・QR決済", paytime: "店頭にて、ご飲食後にお支払いいただきます。持ち帰りの生そばは、お渡し時のお支払いです。", cancel: "ご予約の変更・キャンセルは、前日までにご連絡ください。年越しそばのご予約は、12月28日まで無料で変更・キャンセルできます。", delivery: "お食事は店内で提供します。年越しそば等の生そばは、店頭でのお渡しとなります。", personal: ["氏名・メールアドレス", "ご予約・お問い合わせの内容とご希望日"], purpose: "ご予約の管理、お問い合わせへの回答のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
                    misekata: { op: "ミセカタ制作室", rep: "代表　見方 太郎（架空）", addr: "〒000-0000 架空県架空市青葉台1-2-3（架空の住所です）", tel: "050-0000-0000（架空の番号です）", mail: "hello@misekata.example.jp", court: "東京地方裁判所",
            service: "サイト制作請負「ミセカタ制作室」の制作相談・見積もり受付、ホームページ制作および月額運営サービス",
            contract: "制作の相談・見積もりは無料です。見積もり内容にご同意いただいた時点で制作契約が成立します。月額運営は公開月から開始します。",
            fees: "制作費および月額運営費は、ページ数と機能に応じて見積もりで提示する金額（税込）です。本サイトの料金の目安は要相談としています。",
            extra: "ドメイン取得費など、実費が発生する場合は事前にご案内します。相談・見積もりに追加料金はかかりません。",
            pay: "銀行振込、クレジットカード", paytime: "制作費は契約時、月額運営費は毎月の指定日にお支払いいただきます。",
            cancel: "制作開始前のキャンセルは無料です。制作開始後は進んだ分だけ精算します。月額運営はいつでも解約でき、解約金はありません。",
            delivery: "制作期間は内容により異なります。見積もりの際に目安をご案内し、完成形を確認いただいてから公開します。",
            personal: ["氏名・メールアドレス", "相談・見積もりの内容", "制作にあたってお預かりする写真・文章などの材料"],
            purpose: "制作相談への対応、見積もりの提示、制作・運営の履行、およびこれらに付随する業務のために利用します。",
            delegate: "サイトの公開・運営に必要な範囲で、ホスティング等の外部サービスを利用します。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" },
          curry: { op: "お母さんのライスカレー", rep: "店主　よしこ（架空の情報です）", addr: "〒170-0002 東京都豊島区巣鴨3-12-8（架空の住所です）", tel: "お電話は置いていません（お問い合わせはメールフォームから）", mail: "info@okaasan-curry.example.jp", court: "東京地方裁判所", service: "ライスカレー専門店「お母さんのライスカレー」の店舗サイト、およびお取り置き・団体相談の受付サービス", contract: "お取り置き・団体・貸し切りのご相談は、店舗からの返信をもって確定します。店内でのご注文は、ご注文の時点で成立します。", fees: "メニューの価格は税込表示です。お母さんのライスカレー ¥500、小盛り ¥450、大盛り +¥100、ルー大盛り +¥100、お子様カレー ¥350（甘口の日）、カレーうどん ¥600（冬季のみ）。物販コーナーのルーは ¥260〜¥340、福神漬け ¥280、らっきょう甘酢漬け ¥300、お母さんの割烹着 ¥2,400 です。", extra: "麦茶は無料（おかわり自由）です。トッピングは、とんかつ +¥250、唐揚げ（3個）+¥200、ゆで卵 +¥80 など、メニューの表示によります。", pay: "現金、交通系IC、各種QR決済", paytime: "店頭にて、ご注文時またはご飲食後にお支払いいただきます。物販コーナーの商品はお会計時です。", cancel: "お取り置きの変更・キャンセルは、お渡し前日までにご連絡ください。団体・貸し切りの変更・キャンセルは、3日前までにご連絡ください。", delivery: "お食事は店内で提供します。物販コーナーの商品は、店頭でのお渡しのみです（発送はしていません）。", personal: ["氏名・メールアドレス", "お問い合わせ・お取り置きの内容"], purpose: "お取り置きの管理、お問い合わせへの回答のために利用します。", delegate: "本サイトの運用を外部事業者に委託する場合があります。委託先には、目的の達成に必要な範囲でのみ情報を提供します。" }
        };
        function buildLegal(L, doc) {
          if (doc === "terms") {
            return "<h3>第1条（適用）</h3><p>本規約は、" + L.op + "（以下「当方」）が提供する" + L.service + "（以下「本サービス」）の利用条件を定めるものです。利用者は、本規約に同意のうえ本サービスを利用するものとします。</p>"
              + "<h3>第2条（申し込みと契約の成立）</h3><p>" + L.contract + "</p>"
              + "<h3>第3条（料金と支払い）</h3><p>" + L.fees + "お支払い方法は「" + L.pay + "」です。" + L.paytime + "</p>"
              + "<h3>第4条（キャンセル・変更・解約）</h3><p>" + L.cancel + "</p>"
              + "<h3>第5条（禁止事項）</h3><p>利用者は、虚偽の内容による申し込み、第三者への権利侵害、本サービスの運営を妨げる行為、その他法令または公序良俗に反する行為を行ってはなりません。</p>"
              + "<h3>第6条（提供の中止・免責）</h3><p>天災、設備の故障、その他やむを得ない事由により本サービスの提供を中止する場合は、事前に本サイトまたはメールでお知らせします。中止に伴う取扱いは、第4条の定めに従います。</p>"
              + "<h3>第7条（規約の変更）</h3><p>当方は、必要に応じて本規約を変更できます。変更後の規約は、本サイトに掲載した時点から効力を生じます。</p>"
              + "<h3>第8条（準拠法・管轄）</h3><p>本規約は日本法に準拠します。本サービスに関して紛争が生じた場合は、" + L.court + "を第一審の専属的合意管轄裁判所とします。</p>"
              + "<p style='margin-top:18px;'>以上<br />" + L.op + "</p>";
          }
          if (doc === "privacy") {
            var items = L.personal.map(function (t) { return "<li>" + t + "</li>"; }).join("");
            return "<p>" + L.op + "（以下「当方」）は、本サービスにおける個人情報の取扱いについて、以下のとおり定めます。</p>"
              + "<h3>1. 取得する情報</h3><ul>" + items + "</ul>"
              + "<h3>2. 利用目的</h3><p>" + L.purpose + "</p>"
              + "<h3>3. 第三者への提供</h3><p>当方は、法令に基づく場合を除き、本人の同意なく個人情報を第三者に提供しません。</p>"
              + "<h3>4. 委託</h3><p>" + L.delegate + "</p>"
              + "<h3>5. 安全管理</h3><p>当方は、個人情報の漏えい・滅失・毀損の防止のため、アクセス制限その他の合理的な安全管理措置を講じます。</p>"
              + "<h3>6. 開示・訂正・削除の請求</h3><p>本人からの開示・訂正・利用停止等の請求には、本人確認のうえ、合理的な期間内に対応します。下記の窓口までご連絡ください。</p>"
              + "<h3>7. お問い合わせ窓口</h3><p>" + L.op + "<br />" + L.addr + "<br />メール：" + L.mail + "</p>";
          }
          return "<table class='kv'>"
            + "<tr><th>販売事業者</th><td>" + L.op + "</td></tr>"
            + "<tr><th>運営責任者</th><td>" + L.rep + "</td></tr>"
            + "<tr><th>所在地</th><td>" + L.addr + "</td></tr>"
            + "<tr><th>電話番号</th><td>" + L.tel + "</td></tr>"
            + "<tr><th>メールアドレス</th><td>" + L.mail + "</td></tr>"
            + "<tr><th>販売価格</th><td>" + L.fees + "</td></tr>"
            + "<tr><th>商品代金以外の必要料金</th><td>" + L.extra + "</td></tr>"
            + "<tr><th>支払方法</th><td>" + L.pay + "</td></tr>"
            + "<tr><th>支払時期</th><td>" + L.paytime + "</td></tr>"
            + "<tr><th>引渡し時期</th><td>" + L.delivery + "</td></tr>"
            + "<tr><th>返品・キャンセル</th><td>" + L.cancel + "</td></tr>"
            + "</table>";
        }
        Array.prototype.forEach.call(document.querySelectorAll("[data-legal-for]"), function (el) {
          var L = LEGAL[el.getAttribute("data-legal-for")];
          if (L) el.innerHTML = buildLegal(L, el.getAttribute("data-legal-doc"));
        });

        // ---------- applications list (申し込み一覧・デモ表示) ----------
        var APPS = {
          festival: [["PF-2027-1042", "2026.12.02", "K.S 様", "VIP 2日通し券 ×2", "決済完了", ""], ["PF-2027-1041", "2026.12.02", "M.T 様", "GA 2日通し券 ×4", "決済完了", ""], ["PF-2027-1038", "2026.12.01", "R.H 様", "公式リセール（GA ×1）", "出品中", "wait"], ["PF-2027-1035", "2026.11.30", "某音楽誌 編集部 様", "メディア・関係者申請", "審査中", "wait"]],
          salon: [["R-2612-018", "2026.12.03", "山田 ○子 様", "カット＋カラー／12月10日 11:00", "確定", ""], ["R-2612-017", "2026.12.02", "佐藤 ○美 様", "ヘッドスパ／12月8日 14:00", "確定", ""], ["R-2612-016", "2026.12.02", "鈴木 ○香 様", "回数券の申し込み", "来店時に契約手続き", "wait"], ["R-2612-015", "2026.12.01", "高橋 ○奈 様", "カット／12月6日 10:00", "確認のご連絡待ち", "wait"]],
          esthe: [["E-2612-031", "2026.12.03", "山田 ○子 様", "フェイシャル体験／第1希望 12月9日", "確認連絡済み", ""], ["E-2612-030", "2026.12.02", "伊藤 ○恵 様", "痩身体験／相談して決めたい", "日程調整中", "wait"], ["E-2612-029", "2026.12.01", "渡辺 ○里 様", "ボディ体験／12月7日", "確認連絡済み", ""], ["E-2612-028", "2026.11.30", "中村 ○織 様", "回数プランの申し込み", "来店時に書面でご説明", "wait"]],
          cafe: [["H-2612-052", "2026.12.03", "木村 ○子 様", "豆の定期便／深煎りブレンド 月2回", "次回 12月15日発送", ""], ["H-2612-051", "2026.12.02", "読書会サークル 様", "貸切のご予約／12月20日 夜", "確定", ""], ["H-2612-050", "2026.12.02", "大阪府・T 様", "豆の通信販売／豆200g ×2", "焙煎・発送待ち", "wait"], ["H-2612-049", "2026.12.01", "忘年会ご一行 様", "席のご予約（6名）／12月18日", "確定", ""]],
          company: [["A-2612-014", "2026.12.02", "○○電機株式会社 様", "見積依頼／精密シャフト φ12 L=180", "見積作成中", "wait"], ["A-2612-013", "2026.12.01", "△△精工株式会社 様", "試作依頼／小型ギアユニット 試作5台", "製作中", ""], ["A-2612-012", "2026.11.28", "□□製作所 様", "図面のない相談／現物からの治具製作", "打合せ日程を調整中", "wait"], ["A-2611-047", "2026.11.25", "○○自動車部品株式会社 様", "見積依頼／量産見積", "回答済み", ""]],
          dxtaro: [["DX-2026-0031", "2026.12.02", "○○パートナーズ株式会社 様", "代理店管理システム", "利用中", ""], ["DX-2026-0030", "2026.12.01", "△△工務店 様", "見積・請求書システム", "利用中", ""], ["DX-2026-0029", "2026.11.30", "□□商店 様", "じぶんでサイト作成／リリース案内の希望", "案内待ち", "wait"], ["DX-2026-0028", "2026.11.28", "◇◇建設 様", "見積・請求書システム（建築版）", "申し込み確認中", "wait"]],
          marche: [["SM-2612-021", "2026.12.03", "パン工房 むぎの香 様", "出店申し込み／パン・焼き菓子", "区画確定", ""], ["SM-2612-020", "2026.12.02", "うつわ工房 土の音 様", "出店申し込み／うつわ・雑貨", "区画確定", ""], ["SM-2612-019", "2026.12.01", "○田 ○子 様", "ワークショップ参加／ミニブーケづくり", "受付済み", ""], ["SM-2612-018", "2026.11.30", "△△青果 様", "出店申し込み／野菜・直売", "品目を確認中", "wait"]],
          clinic: [["K-2612-104", "2026.12.03", "山田 ○子 様", "WEB予約／内科・12月9日 午前", "確定", ""], ["K-2612-103", "2026.12.02", "佐藤 ○太 様（4歳）", "WEB予約／小児科・予防接種", "確定", ""], ["K-2612-102", "2026.12.02", "鈴木 ○香 様", "皮膚科（水曜）／12月10日", "確定", ""], ["K-2612-101", "2026.12.01", "○○商事 様", "企業健診の申し込み（12名）", "日程調整中", "wait"]],
          ryokan: [["T-2612-041", "2026.12.03", "高橋 ○夫・○子 様", "宿泊予約／特別室「朧月」・12月24日", "確定", ""], ["T-2612-040", "2026.12.02", "○○家 様", "ご法要後のお食事／昼懐石 12名", "確定", ""], ["T-2612-039", "2026.12.01", "伊藤 ○里 様", "宿泊予約／庭向き「花筏」・1月11日", "空室確認中", "wait"], ["T-2612-038", "2026.11.29", "渡辺 ○織 様", "日帰り・昼席プランの申し込み", "確定", ""]],
          ryotei: [["M-2612-052", "2026.12.03", "○○商事 様", "ご接待／夜会席「松」・竹の間 8名", "確定", ""], ["M-2612-051", "2026.12.02", "金沢 ○家・○家 様", "顔合わせ／夜会席「竹」・竹の間", "確定", ""], ["M-2612-050", "2026.12.01", "中村 ○織 様", "特別会席「加賀百万石」のご予約", "三日前予約で受付", "wait"], ["M-2612-049", "2026.11.30", "○○家 様", "ご法要／松の間 24名", "段取りを相談中", "wait"]],
          french: [["A-2612-033", "2026.12.03", "山田 ○子 様", "ディナーコース「オベール」・2名", "確定", ""], ["A-2612-032", "2026.12.02", "○○夫妻 様", "個室・記念日のご相談／12月20日", "確定", ""], ["A-2612-031", "2026.12.01", "佐藤 ○美 様", "クリスマス特別コースのご予約", "確定", ""], ["A-2612-030", "2026.11.29", "高橋 ○奈 様", "シェフズテーブル「プレステージ」のご相談", "食材の希望を確認中", "wait"]],
          diner: [["S-2612-087", "2026.12.03", "木村 ○子 様", "席のご予約／ブース席 4名・12月12日", "確定", ""], ["S-2612-086", "2026.12.02", "○○サークル 様", "貸切のご相談／24名・1月", "内容を確認中", "wait"], ["S-2612-085", "2026.12.02", "T 様", "テイクアウト／バーガー×2・シェイク×2", "受付済み", ""], ["S-2612-084", "2026.12.01", "忘年会ご一行 様", "席のご予約／ブース席 6名・12月18日", "確定", ""]],
          verde: [["V-2612-061", "2026.12.03", "山田 ○子 様", "コースのご予約／おまかせコース 2名", "確定", ""], ["V-2612-060", "2026.12.02", "○○会 様", "忘年会・貸切プラン／10名", "確定", ""], ["V-2612-059", "2026.12.01", "佐藤 ○美 様", "席のご予約／カウンター 2名", "確定", ""], ["V-2612-058", "2026.11.30", "鈴木 ○香 様", "貸切のご相談／16名・1月", "日程を確認中", "wait"]],
          homura: [["H-2612-073", "2026.12.03", "○○商事 様", "コース・宴会／焔コース 8名・小上がり", "確定", ""], ["H-2612-072", "2026.12.02", "高橋 ○奈 様", "席のご予約／カウンター 2名", "確定", ""], ["H-2612-071", "2026.12.01", "○○会 様", "貸切のご相談／18名・12月26日", "人数の確定待ち", "wait"], ["H-2612-070", "2026.11.29", "伊藤 ○恵 様", "席のご予約／テーブル 4名", "確定", ""]],
          luce: [["L-2612-045", "2026.12.03", "山田 ○子 様", "コースのご予約／ルーチェコース 2名・半個室", "確定", ""], ["L-2612-044", "2026.12.02", "○○社 様", "パーティー・貸切のご相談／28名", "内容を確認中", "wait"], ["L-2612-043", "2026.12.01", "渡辺 ○里 様", "席のご予約／窯前カウンター 2名", "確定", ""], ["L-2612-042", "2026.11.30", "中村 ○織 様", "ランチコースのご予約／4名", "確定", ""]],
          dayservice: [["HD-2612-018", "2026.12.03", "○田 ○子 様", "見学・無料体験の申し込み／12月12日", "日程確定", ""], ["HD-2612-017", "2026.12.02", "○○ケアプランセンター 様", "ケアマネジャーからのご紹介／空き状況の確認", "空き状況を回答済み", ""], ["HD-2612-016", "2026.12.01", "佐藤 ○男 様", "ご利用の相談／介護認定の申請中", "相談日を調整中", "wait"], ["HD-2612-015", "2026.11.29", "鈴木 ○香 様", "見学の申し込み／ご家族同行", "日程確定", ""]],
          carehome: [["AZ-2612-026", "2026.12.03", "高橋 ○子 様", "見学・相談の予約／12月13日", "日程確定", ""], ["AZ-2612-025", "2026.12.02", "○○家 様", "入居申し込み／特養・要介護4", "面談日を調整中", "wait"], ["AZ-2612-024", "2026.12.01", "伊藤 ○里 様", "デイサービス無料体験／12月9日", "日程確定", ""], ["AZ-2612-023", "2026.11.28", "渡辺 ○織 様", "ショートステイの相談／1月・3泊", "空き状況を確認中", "wait"]],
          transport: [["AE-2612-031", "2026.12.03", "○○電機株式会社 様", "見積もり依頼／4tチャーター・川口〜名古屋", "見積回答済み", ""], ["AE-2612-030", "2026.12.02", "△△食品株式会社 様", "冷蔵輸送の相談／定期便の委託", "条件を確認中", "wait"], ["AE-2612-029", "2026.12.01", "□□商事株式会社 様", "倉庫保管の相談／常温 50坪", "現地確認の日程を調整中", "wait"], ["AE-2612-028", "2026.11.28", "◇◇製作所 様", "見積もり依頼／10tウイング・幹線輸送", "見積回答済み", ""]],
          grouphome: [["SA-2612-014", "2026.12.03", "○田 ○子 様", "見学の申し込み／12月14日・ご家族同行", "日程確定", ""], ["SA-2612-013", "2026.12.02", "佐藤 ○男 様", "体験入居の申し込み／1泊・12月", "日程を調整中", "wait"], ["SA-2612-012", "2026.11.30", "○○地域包括支援センター 様", "入居のご相談／空室状況の確認", "空き1室をご案内済み", ""], ["SA-2612-011", "2026.11.27", "鈴木 ○香 様", "入居のご相談／料金について", "資料を送付済み", ""]],
          dental: [["SD-2612-104", "2026.12.03", "山田 ○子 様", "WEB予約／定期検診・クリーニング・12月10日", "確定", ""], ["SD-2612-103", "2026.12.02", "佐藤 ○太 様（6歳）", "WEB予約／小児歯科・12月7日", "確定", ""], ["SD-2612-102", "2026.12.02", "鈴木 ○香 様", "矯正相談（無料）／マウスピース矯正", "確定", ""], ["SD-2612-101", "2026.12.01", "高橋 ○奈 様", "急患・痛み／当日枠のご案内", "本日ご案内済み", "wait"]],
          market: [["HM-2612-052", "2026.12.05", "会員 ○子 様", "今日のクーポン受け取り／お会計5%OFF", "発行済み", ""], ["HM-2612-051", "2026.12.05", "会員 ○男 様", "プッシュ通知の登録", "登録完了", ""], ["HM-2612-050", "2026.12.04", "○田 ○子 様", "宅配の申し込み／当日17時まで受付分", "配達完了", ""], ["HM-2612-049", "2026.12.04", "会員 ○香 様", "ネット注文・店頭受取／本日の特売品", "受取待ち", "wait"]],
          roadside: [["MJ-2612-021", "2026.12.03", "山田 ○子 様", "そば打ち体験のご予約／第3土曜・2名", "受付済み", ""],
["MJ-2612-020", "2026.12.02", "○○商事 様", "谷の恵みギフトセットの発送相談／10セット", "送料を確認中", "wait"],
["MJ-2612-019", "2026.12.01", "高橋 ○夫 様", "週末の収穫体験／家族4名・土曜", "受付済み", ""],
["MJ-2612-018", "2026.11.30", "新規生産者 様", "直売所への出荷のご相談", "面談日を調整中", "wait"]],
          estate: [["SM-2612-104", "2026.12.03", "T・S 様", "内見のご予約／大宮区 2LDK・週末希望", "日程確定", ""],
["SM-2612-103", "2026.12.02", "K・M 様", "購入のご相談／北区 戸建て・資金計画から", "面談日を調整中", "wait"],
["SM-2612-102", "2026.12.01", "S・Y 様", "売却・無料査定の申し込み／見沼区 ご実家", "査定訪問の日程を調整中", "wait"],
["SM-2612-101", "2026.11.30", "A・N 様", "賃貸の物件問い合わせ／1K・駅近希望", "回答済み", ""]],
          usedcar: [["DK-2612-104", "2026.12.03", "T・K 様", "在庫車両の問い合わせ／ハスラー DG-1042", "在庫を確認中", "wait"],
["DK-2612-103", "2026.12.02", "S・M 様", "来店予約／週末・試乗希望", "日程確定", ""],
["DK-2612-102", "2026.12.01", "Y・A 様", "買取査定の申し込み／長く乗った軽自動車", "査定日を調整中", "wait"],
["DK-2612-101", "2026.11.30", "H・N 様", "車検のご相談／代車希望", "回答済み", ""]],
          bankin: [["GK-2612-104", "2026.12.03", "K・T 様", "写真見積もりの相談／ドアのキズ・ヘコミ", "概算見積もりを返信済み", ""],
["GK-2612-103", "2026.12.02", "M・S 様", "入庫のご予約／バンパー修理・代車希望", "入庫日を調整中", "wait"],
["GK-2612-102", "2026.12.01", "A・Y 様", "保険修理のご相談／追突事故", "現車確認の日程を調整中", "wait"],
["GK-2612-101", "2026.11.30", "R・N 様", "全塗装のご相談／旧車レストア", "回答済み", ""]],
          tuning: [["AX-2612-104", "2026.12.03", "Y・T 様", "見積・作業の相談／GR86 ECU現車合わせ", "見積書を発行済み", ""],
["AX-2612-103", "2026.12.02", "K・M 様", "走行会の申込み／袖ヶ浦・1月17日", "受付済み", ""],
["AX-2612-102", "2026.12.01", "S・H 様", "パーツの在庫確認／チタンマフラー", "在庫を確認中", "wait"],
["AX-2612-101", "2026.11.30", "R・D 様", "ECUセッティングのご相談／RX-8", "日程を調整中", "wait"]],
          bicycle: [["PK-2612-104", "2026.12.03", "D・H 様", "修理の相談／電動アシストのバッテリー診断", "診断日を調整中", "wait"],
["PK-2612-103", "2026.12.02", "F・M 様", "試乗の希望／デイリー e（子乗せ相談も）", "来店日が確定", ""],
["PK-2612-102", "2026.12.01", "K・S 様", "在庫の問い合わせ／アーバンクロス700", "在庫あり・回答済み", ""],
["PK-2612-101", "2026.11.30", "T・A 様", "カスタムの相談／サドル・タイヤ交換", "回答済み", ""]],
          yaoya: [["MH-2612-104", "2026.12.03", "Y・H 様", "配達のご注文／特売セット・阿佐谷南", "受付済み", ""],
["MH-2612-103", "2026.12.02", "K・T 様", "贈答・箱詰めのご相談／果物詰め合わせ", "内容を確認中", "wait"],
["MH-2612-102", "2026.12.01", "居酒屋 ○○ 様", "業務用のご相談／朝の仕入れ便", "回答済み", ""],
["MH-2612-101", "2026.11.30", "S・M 様", "入荷の問い合わせ／贈答用メロン", "回答済み", ""]],
          ramen: [["TM-2612-012", "2026.12.03", "○○編集部 様", "取材・撮影のご相談／自家製麺の工程", "日程を調整中", "wait"],
["TM-2612-011", "2026.12.02", "中野 ○子 様", "貸切のご相談／9席・12月20日 夜", "内容を確認中", "wait"],
["TM-2612-010", "2026.12.01", "T 様", "店舗について／アレルギーの確認", "回答済み", ""],
["TM-2612-009", "2026.11.29", "○○会 様", "貸切のご相談／忘年会・1月", "回答済み", ""]],
          sushi: [["UT-2612-104", "2026.12.03", "K・T 様", "ご予約／土曜 夜・おまかせ「竹」2名", "返信済み・確定", ""],
["UT-2612-103", "2026.12.02", "S・M 様", "持ち帰りのご注文／特上ちらし 4人前", "受付済み", ""],
["UT-2612-102", "2026.12.01", "A・Y 様", "貸切のご相談／8名・記念日", "日程を調整中", "wait"],
["UT-2612-101", "2026.11.30", "H・N 様", "ご予約／ランチ・カウンター2名", "確定", ""]],
          soba: [["GA-2612-104", "2026.12.03", "M・K 様", "年越しそばのご予約／生そば二人前", "受付済み", ""],
["GA-2612-103", "2026.12.02", "T・S 様", "玄庵御膳のご予約／4名・週末", "ご予約を確定", ""],
["GA-2612-102", "2026.12.01", "Y・A 様", "お問い合わせ／貸切のご相談", "日程を調整中", "wait"],
["GA-2612-101", "2026.11.30", "H・N 様", "お問い合わせ／そばアレルギーについて", "回答済み", ""]],
          misekata: [["MK-2612-012", "2026.12.08", "○○美容室 様", "制作の相談／新規サイト", "相談日程を調整中", "wait"], ["MK-2612-011", "2026.12.07", "△△食堂 様", "見積もり依頼／トップ＋メニュー", "見積もり作成中", "wait"], ["MK-2612-010", "2026.12.05", "□□工務店 様", "リニューアル相談／既存サイトの作り替え", "制作中", ""], ["MK-2612-009", "2026.12.03", "○○サロン 様", "制作の相談／動画スクラブ希望", "公開済み・運営中", ""]],
          curry: [["OK-2612-018", "2026.12.04", "山田 ○子 様", "お取り置き／バーモントカレー 中辛 ×2", "受付済み", ""],
["OK-2612-017", "2026.12.03", "○○町内会 様", "団体・貸し切り相談／12月20日 昼・15名", "内容を確認中", "wait"],
["OK-2612-016", "2026.12.02", "佐藤 ○太 様", "お取り置き／ジャワカレー 辛口 ×1・福神漬け ×1", "お渡し済み", ""],
["OK-2612-015", "2026.12.01", "地域情報誌 編集部 様", "取材のご相談", "日程を調整中", "wait"]]
        };
        Array.prototype.forEach.call(document.querySelectorAll("[data-apps-for]"), function (el) {
          var rows = APPS[el.getAttribute("data-apps-for")] || [];
          el.innerHTML = rows.map(function (r) {
            return '<li><span class="no">' + r[0] + "<br />" + r[1] + '</span><span class="what"><b>' + r[2] + "</b><span>" + r[3] + '</span></span><span class="st' + (r[5] === "wait" ? " wait" : "") + '">' + r[4] + "</span></li>";
          }).join("");
        });

        route();
      })();
    
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 17 ---- */
(function(){
try{

      /* コンソール埋め込み連携（Base書庫をサイトのままフルで出す用）。
         単体で開いたときは何もしない（見た目・動きは公開サイトのまま）。
         埋め込まれたときだけ:
         - リンクは内部・外部とも遷移させず、親へ知らせるだけ
           （ページ切り替えはコンソール側のタブだけ）
         - 場所指定（pick-mode）・試し色（appearance）・選択解除を親から受ける
         - ハッシュが変わっても開いたページへ戻す */
      (function () {
        if (window.parent === window) return;
        var ALLOWED = ["https://dx-taro.web.app", "https://api.dx-taro.com",
          "https://dx-taro-builder.vercel.app", "http://localhost:5000", "http://127.0.0.1:5000"];
        var pickMode = false, picked = [], prevStyles = new WeakMap(), suppressClickUntil = 0;
        var selBoxes = [], selToolbar = null, selUiRunning = false;
        function post(msg) { window.parent.postMessage(msg, "*"); }
        function elPath(el) {
          var parts = [], node = el;
          while (node && node.nodeType === 1 && node !== document.documentElement) {
            var tag = node.tagName.toLowerCase(), parent = node.parentElement;
            if (parent) {
              var same = Array.prototype.filter.call(parent.children, function (c) { return c.tagName === node.tagName; });
              if (same.length > 1) tag += ":nth-of-type(" + (same.indexOf(node) + 1) + ")";
            }
            parts.unshift(tag); node = parent;
          }
          return "html > " + parts.join(" > ");
        }
        function describe(el) {
          var r = el.getBoundingClientRect();
          var cls = (typeof el.className === "string" ? el.className.trim().split(/\s+/).filter(Boolean).slice(0, 3) : []);
          var text = (el.innerText || el.textContent || "").trim().replace(/\s+/g, " ").slice(0, 40);
          return {
            label: el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (cls.length ? "." + cls.join(".") : ""),
            tag: el.tagName.toLowerCase(), id: el.id || "", classes: cls, text: text,
            path: elPath(el),
            x: Math.round(r.left / innerWidth * 100), y: Math.round(r.top / innerHeight * 100),
            w: Math.round(r.width / innerWidth * 100), h: Math.round(r.height / innerHeight * 100),
            rectPx: { left: Math.round(r.left + window.scrollX), top: Math.round(r.top + window.scrollY),
              width: Math.round(r.width), height: Math.round(r.height) }
          };
        }
        function highlight(el, on) {
          if (on) {
            if (!prevStyles.has(el)) prevStyles.set(el, { outline: el.style.outline, outlineOffset: el.style.outlineOffset });
            el.style.outline = "3px solid #ff7a1a"; el.style.outlineOffset = "-3px";
          } else {
            var p = prevStyles.get(el);
            if (p) { el.style.outline = p.outline; el.style.outlineOffset = p.outlineOffset; }
          }
        }
        function clearPicked() {
          picked.forEach(function (el) { highlight(el, false); });
          picked = []; removeSelUi();
        }
        function sendPicked(cleared) {
          post({ type: "dx-taro-preview-elements", elements: picked.map(describe), cleared: !!cleared });
        }
        /* 選択の枠は outline だけに頼らない（文字・SVG・インライン要素では描かれない）。
           枠は別レイヤーで重ね、確定ボタンを出す。参照側なので移動ボタンは無い。 */
        function removeSelUi() {
          selBoxes.forEach(function (b) { b.remove(); }); selBoxes = [];
          if (selToolbar) { selToolbar.remove(); selToolbar = null; }
        }
        function layoutSelUi() {
          if (!picked.length || !document.body) { removeSelUi(); return; }
          while (selBoxes.length < picked.length) {
            var box = document.createElement("div");
            box.setAttribute("data-dx-sel-box", "1");
            box.style.cssText = "position:absolute;z-index:2147483646;pointer-events:none;border:3px solid #ff7a1a;border-radius:2px;box-sizing:border-box";
            document.body.appendChild(box); selBoxes.push(box);
          }
          while (selBoxes.length > picked.length) selBoxes.pop().remove();
          picked.forEach(function (el, i) {
            var r = el.getBoundingClientRect(), box = selBoxes[i];
            box.style.left = (r.left + window.scrollX - 3) + "px";
            box.style.top = (r.top + window.scrollY - 3) + "px";
            box.style.width = Math.max(6, r.width + 6) + "px";
            box.style.height = Math.max(6, r.height + 6) + "px";
          });
          if (!selToolbar) {
            selToolbar = document.createElement("div");
            selToolbar.setAttribute("data-dx-sel-toolbar", "1");
            selToolbar.style.cssText = "position:absolute;z-index:2147483647;display:flex;gap:6px;padding:4px;background:rgba(20,20,20,.88);border-radius:999px;box-shadow:0 4px 16px rgba(0,0,0,.35);font-family:sans-serif";
            var confirmBtn = document.createElement("button");
            confirmBtn.type = "button"; confirmBtn.textContent = "確定";
            confirmBtn.style.cssText = "border:0;border-radius:999px;padding:8px 18px;font-size:14px;font-weight:700;cursor:pointer;touch-action:manipulation;background:#ff7a1a;color:#fff";
            confirmBtn.addEventListener("pointerdown", function (e) { e.stopPropagation(); }, true);
            confirmBtn.addEventListener("click", function (e) {
              e.preventDefault(); e.stopPropagation();
              if (picked.length) post({ type: "dx-taro-preview-confirmed", elements: picked.map(describe), drag: null });
              confirmBtn.textContent = "確定しました";
              setTimeout(function () { confirmBtn.textContent = "確定"; }, 1600);
            }, true);
            selToolbar.appendChild(confirmBtn);
            document.body.appendChild(selToolbar);
          }
          var last = picked[picked.length - 1].getBoundingClientRect();
          var bw = selToolbar.offsetWidth || 110, bh = selToolbar.offsetHeight || 44;
          var left = Math.max(6, Math.min(last.left + window.scrollX, window.scrollX + innerWidth - bw - 6));
          var top = last.top - bh - 10;
          if (top < 6) top = last.bottom + 10;
          selToolbar.style.left = left + "px";
          selToolbar.style.top = (top + window.scrollY) + "px";
        }
        function selUiLoop() {
          if (!picked.length) { selUiRunning = false; return; }
          layoutSelUi();
          requestAnimationFrame(selUiLoop);
        }
        function syncSelectionUi() {
          if (!picked.length) { removeSelUi(); return; }
          layoutSelUi();
          if (!selUiRunning) { selUiRunning = true; requestAnimationFrame(selUiLoop); }
        }
        /* ---- 試しの色（表示だけ。保存しない） ---- */
        var trialOriginals = new WeakMap(), themeSnapshot = null;
        function parseRgb(v) {
          var m = String(v || "").match(/rgba?\(([^)]+)\)/);
          if (!m) return null;
          var p = m[1].split(",").map(function (x) { return parseFloat(x); });
          return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
        }
        function rgbToHsl(r, g, b) {
          r /= 255; g /= 255; b /= 255;
          var max = Math.max(r, g, b), min = Math.min(r, g, b), l = (max + min) / 2, d = max - min, h = 0;
          var s = d === 0 ? 0 : d / (1 - Math.abs(2 * l - 1));
          if (d !== 0) {
            if (max === r) h = 60 * (((g - b) / d) % 6);
            else if (max === g) h = 60 * ((b - r) / d + 2);
            else h = 60 * ((r - g) / d + 4);
          }
          return { h: (h + 360) % 360, s: s * 100, l: l * 100 };
        }
        function hslCss(h, s, l, a) {
          var hue = ((h % 360) + 360) % 360;
          return (a === undefined || a >= 1)
            ? "hsl(" + hue + "," + s + "%," + l + "%)"
            : "hsla(" + hue + "," + s + "%," + l + "%," + a + ")";
        }
        var THEME_PROPS = ["backgroundColor", "color", "borderTopColor", "borderRightColor", "borderBottomColor", "borderLeftColor"];
        function snapshotTheme() {
          themeSnapshot = [];
          var els = [document.documentElement, document.body];
          Array.prototype.forEach.call(document.body.querySelectorAll("*"), function (el) { els.push(el); });
          els.forEach(function (el) {
            if (!el) return;
            var cs = getComputedStyle(el), props = {}, any = false;
            THEME_PROPS.forEach(function (prop) {
              var c = parseRgb(cs[prop]);
              if (c && c.a > 0) { props[prop] = { inline: el.style[prop] || "", computed: cs[prop] }; any = true; }
            });
            if (any) themeSnapshot.push({ el: el, props: props });
          });
        }
        function restoreTheme() {
          if (!themeSnapshot) return;
          themeSnapshot.forEach(function (rec) {
            Object.keys(rec.props).forEach(function (prop) { rec.el.style[prop] = rec.props[prop].inline; });
          });
        }
        function applyTheme(hex) {
          restoreTheme();
          if (!hex) return;
          var m = String(hex).match(/^#([0-9a-f]{6})$/i);
          if (!m) return;
          if (!themeSnapshot) snapshotTheme();
          var t = rgbToHsl(parseInt(m[1].slice(0, 2), 16), parseInt(m[1].slice(2, 4), 16), parseInt(m[1].slice(4, 6), 16));
          /* 基調色からの色相差を保って全体を回す */
          var BASE_HUE = 24;
          themeSnapshot.forEach(function (rec) {
            Object.keys(rec.props).forEach(function (prop) {
              var c = parseRgb(rec.props[prop].computed);
              if (!c || c.a === 0) return;
              var hsl = rgbToHsl(c.r, c.g, c.b);
              if (hsl.s < 10) return; /* 無彩色はそのまま */
              var hue = t.h + (hsl.h - BASE_HUE) * 0.35;
              var sat = Math.min(90, Math.max(hsl.s * Math.min(1, 0.25 + t.s / 60), 18 * Math.min(1, t.s / 45)));
              rec.el.style[prop] = hslCss(hue, sat, hsl.l, c.a);
            });
          });
        }
        function applyTrials(trials) {
          document.querySelectorAll("[data-dx-trial]").forEach(function (el) {
            var o = trialOriginals.get(el);
            if (o) { el.style.backgroundColor = o.bg; el.style.color = o.color; el.style.borderColor = o.border; }
            trialOriginals.delete(el); el.removeAttribute("data-dx-trial");
          });
          (trials || []).forEach(function (t) {
            if (!t.path || !t.color) return;
            var el = null;
            try { el = document.querySelector(t.path); } catch (_) {}
            if (!el) return;
            if (!trialOriginals.has(el)) {
              trialOriginals.set(el, { bg: el.style.backgroundColor || "", color: el.style.color || "", border: el.style.borderColor || "" });
            }
            el.setAttribute("data-dx-trial", "1");
            var cs = getComputedStyle(el), bg = parseRgb(cs.backgroundColor), tag = el.tagName.toLowerCase();
            if (tag === "button" || tag === "a" || tag === "input" || (bg && bg.a > 0)) {
              el.style.backgroundColor = t.color;
              if (parseFloat(cs.borderTopWidth) > 0) el.style.borderColor = t.color;
            } else el.style.color = t.color;
          });
        }
        window.addEventListener("message", function (e) {
          if (ALLOWED.indexOf(e.origin) < 0) return;
          var d = e.data || {};
          if (d.type === "dx-taro-preview-pick-mode") {
            pickMode = !!d.enabled;
            if (document.documentElement) document.documentElement.style.cursor = pickMode ? "pointer" : "";
          }
          if (d.type === "dx-taro-preview-clear-selection") { clearPicked(); sendPicked(!d.keepRange); }
          if (d.type === "dx-taro-preview-appearance") {
            applyTrials([]);
            applyTheme(d.themeColor || null);
            applyTrials(d.trials || []);
            picked.forEach(function (el) { highlight(el, true); });
            layoutSelUi();
          }
          if (d.type === "dx-taro-preview-pause-media") {
            document.querySelectorAll("video").forEach(function (v) { try { v.pause(); } catch (_) {} });
          }
        });
        /* ページ切り替えはコンソール側のタブだけ。
           親から dx-taro-embedded-navigate で指示されたハッシュだけ許可し、
           リンクやページ内JSでハッシュが変わったら許可済みページへ戻す。
           （タブで src のハッシュだけ変えても、ここで戻してしまうと
             どのタブを押してもトップが出るバグになる） */
        var allowedHash = location.hash;
        var revertingHash = false;
        window.addEventListener("message", function (e) {
          if (ALLOWED.indexOf(e.origin) < 0) return;
          var d = e.data || {};
          if (d.type === "dx-taro-embedded-navigate" && typeof d.hash === "string" &&
              /^#\/base\/[a-z]+(-scrub)?(\/[\w-]+)?$/.test(d.hash)) {
            var ownSlug = (location.pathname.match(/^\/base\/([a-z]+)\//) || [])[1];
            var targetSlug = (d.hash.match(/^#\/base\/([a-z]+)/) || [])[1];
            if (ownSlug && targetSlug && targetSlug !== ownSlug) {
              location.href = "/base/" + targetSlug + "/?embed=1" + d.hash;
              return;
            }
            allowedHash = d.hash;
            if (location.hash !== d.hash) location.hash = d.hash;
          }
        });
        window.addEventListener("hashchange", function () {
          if (revertingHash) { revertingHash = false; return; }
          if (location.hash === allowedHash) return;
          revertingHash = true;
          location.hash = allowedHash;
          post({ type: "dx-taro-preview-nav", href: location.hash });
        });
        function pickAt(el, multi) {
          if (!el || el.nodeType !== 1) return;
          if (!multi && (el === document.body || el === document.documentElement)) {
            clearPicked(); sendPicked(true); return;
          }
          var idx = picked.indexOf(el);
          if (multi) {
            if (idx >= 0) { picked.splice(idx, 1); highlight(el, false); }
            else { picked.push(el); highlight(el, true); }
            syncSelectionUi();
            sendPicked(picked.length === 0);
          } else if (idx >= 0 && picked.length === 1) {
            clearPicked(); sendPicked(true);
          } else {
            clearPicked(); picked = [el]; highlight(el, true); syncSelectionUi(); sendPicked();
          }
        }
        /* スマホ（iPhone）ではリンクやボタンでない要素へのタップで click が
           飛ばない事があり、場所指定が効かなかった。タップ自体でも選べるようにする。
           スクロールした指は pointercancel／移動量で外れる。 */
        var tapStart = null;
        document.addEventListener("pointerdown", function (e) {
          if (!pickMode || e.pointerType === "mouse") return;
          if (selToolbar && selToolbar.contains(e.target)) { tapStart = null; return; }
          tapStart = { id: e.pointerId, x: e.clientX, y: e.clientY, t: Date.now() };
        }, true);
        document.addEventListener("pointercancel", function () { tapStart = null; }, true);
        document.addEventListener("pointerup", function (e) {
          if (!pickMode || !tapStart || e.pointerId !== tapStart.id) return;
          var st = tapStart; tapStart = null;
          if (Date.now() - st.t > 700) return;
          if (Math.abs(e.clientX - st.x) > 12 || Math.abs(e.clientY - st.y) > 12) return;
          e.preventDefault(); e.stopPropagation();
          suppressClickUntil = Date.now() + 700;
          pickAt(e.target, false);
        }, false);
        document.addEventListener("click", function (e) {
          if (selToolbar && selToolbar.contains(e.target)) return;
          if (Date.now() < suppressClickUntil) {
            e.preventDefault(); e.stopPropagation(); return;
          }
          if (pickMode) {
            e.preventDefault(); e.stopPropagation();
            pickAt(e.target, e.metaKey || e.shiftKey || e.ctrlKey);
            return;
          }
          var a = e.target.closest ? e.target.closest("a[href]") : null;
          if (!a) return;
          var href = a.getAttribute("href") || "";
          /* 埋め込みプレビューではリンクでページを切り替えない。
             ページ切り替えはコンソール側のタブだけ。 */
          e.preventDefault(); e.stopPropagation();
          post({ type: "dx-taro-preview-nav", href: href });
        }, true);
        /* 中を下へスクロールしたら親の詳細バーを仕舞えるよう位置を知らせる */
        var scrollTick = false;
        window.addEventListener("scroll", function () {
          if (scrollTick) return;
          scrollTick = true;
          requestAnimationFrame(function () {
            scrollTick = false;
            post({ type: "dx-taro-preview-scroll", x: window.scrollX, y: window.scrollY });
          });
        }, { passive: true });
        document.addEventListener("selectstart", function (e) { if (pickMode) e.preventDefault(); }, true);
      })();
    
}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 18 ---- */
(function(){
try{

/* DX-taro Base: 本サイトトップと同じ演出（.dxfull内だけ） */

      (function () {
        var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

        /* --- scroll progress bar --- */
        var prog = document.getElementById("dxf-progress");
        function setProgress() {
          var h = document.documentElement;
          var max = h.scrollHeight - h.clientHeight;
          if(prog) prog.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
        }
        window.addEventListener("scroll", setProgress, { passive: true });
        setProgress();

        /* --- duplicate marquees for seamless loop --- */
        ["dxf-marquee-track", "dxf-marquee-track-2", "dxf-tape-track", "dxf-side-track"].forEach(function (id) {
          var t = document.getElementById(id);
          if (t && !t.dataset.dup) { t.innerHTML += t.innerHTML; t.dataset.dup="1"; }
        });

        /* --- rotating status messages --- */
        var msgs = [
          "見積の下書きができました ― 内容を確認してください",
          "「送っておいて」で、請求書を送信しました",
          "現場写真から、報告書の下書きを作成しました",
          "代理店の報酬計算が、一瞬で終わりました",
          "新しいメールが届いています ― 要約を作成しました"
        ];
        var msgEl = document.getElementById("dxf-status-msg");
        var mi = 0;
        if (!reduce) {
          setInterval(function () {
            mi = (mi + 1) % msgs.length;
            msgEl.classList.remove("swap");
            void msgEl.offsetWidth;
            msgEl.textContent = msgs[mi];
            msgEl.classList.add("swap");
          }, 3400);
        }

        /* --- HUD core number: alive, jittering --- */
        var coreEl = document.getElementById("dxf-hud-core");
        var core = 97.4;
        if (!reduce) {
          setInterval(function () {
            core += (Math.random() - 0.5) * 2.4;
            if (core > 99.6) core = 99.6;
            if (core < 91) core = 91 + Math.random();
            coreEl.textContent = core.toFixed(1);
          }, 620);
        }

        /* --- waveform canvas --- */
        var wave = document.getElementById("dxf-wave");
        if (wave) {
          var wctx = wave.getContext("2d");
          var t = 0;
          function drawWave() {
            var W = wave.width, H = wave.height;
            wctx.clearRect(0, 0, W, H);
            wctx.beginPath();
            for (var x = 0; x <= W; x += 2) {
              var y = H / 2
                + Math.sin(x * 0.09 + t) * 7
                + Math.sin(x * 0.023 - t * 1.7) * 4
                + Math.sin(x * 0.31 + t * 2.3) * 1.6;
              if (x === 0) wctx.moveTo(x, y); else wctx.lineTo(x, y);
            }
            wctx.strokeStyle = "rgba(255,164,31,.95)";
            wctx.lineWidth = 1.8;
            wctx.stroke();
            wctx.beginPath();
            for (var x2 = 0; x2 <= W; x2 += 2) {
              var y2 = H / 2 + Math.sin(x2 * 0.06 - t * 0.8) * 9;
              if (x2 === 0) wctx.moveTo(x2, y2); else wctx.lineTo(x2, y2);
            }
            wctx.strokeStyle = "rgba(87,200,255,.5)";
            wctx.lineWidth = 1.2;
            wctx.stroke();
            t += 0.055;
            if (!reduce) requestAnimationFrame(drawWave);
          }
          drawWave();
        }

        /* --- hero particle canvas --- */
        var cv = document.getElementById("dxf-fx-canvas");
        var hero = document.querySelector("#view-dxtaro .dxfull .hero");
        if (cv && hero) {
          var ctx = cv.getContext("2d");
          var W2 = 0, H2 = 0, parts = [];
          function resize() {
            W2 = cv.width = hero.offsetWidth;
            H2 = cv.height = hero.offsetHeight;
          }
          function makeParts() {
            parts = [];
            var n = Math.min(130, Math.floor(W2 / 11));
            for (var i = 0; i < n; i++) {
              parts.push({
                x: Math.random() * W2,
                y: Math.random() * H2,
                r: Math.random() * 2 + 0.4,
                vx: (Math.random() - 0.5) * 0.26,
                vy: -Math.random() * 0.4 - 0.05,
                o: Math.random() * 0.6 + 0.18,
                org: Math.random() > 0.68
              });
            }
          }
          function tick() {
            ctx.clearRect(0, 0, W2, H2);
            for (var i = 0; i < parts.length; i++) {
              var p = parts[i];
              p.x += p.vx; p.y += p.vy;
              if (p.y < -6) { p.y = H2 + 6; p.x = Math.random() * W2; }
              if (p.x < -6) p.x = W2 + 6;
              if (p.x > W2 + 6) p.x = -6;
              ctx.beginPath();
              ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
              ctx.fillStyle = p.org
                ? "rgba(255,150,50," + p.o + ")"
                : "rgba(120,190,255," + p.o * 0.8 + ")";
              ctx.fill();
            }
            requestAnimationFrame(tick);
          }
          resize(); makeParts();
          if (reduce) {
            /* draw one static frame */
            for (var j = 0; j < parts.length; j++) {
              var q = parts[j];
              ctx.beginPath();
              ctx.arc(q.x, q.y, q.r, 0, Math.PI * 2);
              ctx.fillStyle = "rgba(140,190,255,.4)";
              ctx.fill();
            }
          } else {
            tick();
          }
          var rto;
          window.addEventListener("resize", function () {
            clearTimeout(rto);
            rto = setTimeout(function () { resize(); makeParts(); }, 200);
          });
        }

        /* --- hero tilt (fine pointers only) --- */
        var jarvis = document.getElementById("dxf-jarvis");
        if (jarvis && hero && !reduce && window.matchMedia("(pointer: fine)").matches) {
          hero.addEventListener("mousemove", function (e) {
            var r = hero.getBoundingClientRect();
            var dx = (e.clientX - r.left) / r.width - 0.5;
            var dy = (e.clientY - r.top) / r.height - 0.5;
            jarvis.style.transform = "translate(" + dx * 18 + "px," + dy * 12 + "px)";
          });
          hero.addEventListener("mouseleave", function () {
            jarvis.style.transform = "";
          });
        }

        /* --- scroll reveal (with guaranteed-visibility fallbacks) --- */
        var targets = document.querySelectorAll("#view-dxtaro .dxfull .rv");
        function revealAll() {
          document.documentElement.classList.add("no-anim");
          targets.forEach(function (el) { el.classList.add("in"); });
        }
        if ("IntersectionObserver" in window && !reduce) {
          var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (en) {
              if (en.isIntersecting) {
                en.target.classList.add("in");
                io.unobserve(en.target);
              }
            });
          }, { threshold: 0, rootMargin: "0px 0px 320px 0px" });
          targets.forEach(function (el) { io.observe(el); });
          /* Fallback: content must never stay hidden — reveal everything
             shortly after load regardless of scroll position. */
          window.addEventListener("load", function () {
            setTimeout(revealAll, 1600);
          });
          setTimeout(revealAll, 4500);
        } else {
          revealAll();
        }
      })();
    

}catch(e){if(window.console)console.warn(e);}
})();
/* ---- chunk 19 ---- */
(function(){
try{

/* DX-taro Base full top: ページ内アンカー(#dxf-*)はハッシュルーターに渡さずスクロール */
document.addEventListener('click',function(e){
  var a=e.target.closest && e.target.closest('#view-dxtaro .dxfull a[href^="#dxf-"]');
  if(!a) return;
  var t=document.getElementById(a.getAttribute('href').slice(1));
  if(t){ e.preventDefault(); t.scrollIntoView({behavior:'smooth',block:'start'}); }
});

}catch(e){if(window.console)console.warn(e);}
})();