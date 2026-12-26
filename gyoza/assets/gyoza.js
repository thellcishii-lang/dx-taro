const COUNTRIES=[
 {country:"ネパール",name:"モモ",flag:"🇳🇵",img:"/gyoza/assets/img/momo.jpg",price:"620円",tag1:"蒸し／焼き蒸し",tag2:"アチャール添え",
  desc:"チベット文化圏で生まれ、ネパールの国民食になった包み。肉の旨味とスパイスに、トマトとゴマの辛いソース「アチャール」が決め手。蒸しは柔らかくジューシー、底をカリッと焼いて蒸す「コテイ」は香ばしさが加わります。"},
 {country:"モンゴル",name:"ボーズ",flag:"🇲🇳",img:"/gyoza/assets/img/mongolia-buuz.jpg",price:"680円",tag1:"蒸し",tag2:"肉汁じゅわっと",
  desc:"モンゴルを代表する蒸し餃子。羊肉や牛肉と玉ねぎをもちっとした皮で包み、塩・コショウでシンプルに。噛むと熱々の肉汁があふれるので、たれをつけず蒸したてをそのままどうぞ。旧正月（ツァガーン・サル）やお祝いの席の定番です。"},
 {country:"コロンビア",name:"エンパナーダ",flag:"🇨🇴",img:"/gyoza/assets/img/colombia-empanada.jpg",price:"580円",tag1:"揚げ",tag2:"ピリ辛アヒソース",
  desc:"スペインから伝わった包み料理が、コロンビアではとうもろこし粉の生地になりました。牛肉とじゃがいも、炒め玉ねぎとトマトの具を半月形に包んで揚げる、屋台の国民的軽食です。酢と香味野菜の爽やかなピリ辛ソース「アヒ」とライムでどうぞ。"},
 {country:"ウズベキスタン",name:"サムサ",flag:"🇺🇿",img:"/gyoza/assets/img/uzbek-samsa.jpg",price:"680円",tag1:"窯焼き",tag2:"羊肉・玉ねぎ",
  desc:"粘土の窯タンドールの内壁に貼り付けて焼く、ウズベキスタンの包みパイ。手切り羊肉とたっぷりの玉ねぎをクミンと黒胡椒で味付けし、三角形に包んで黒ごまを振ります。焼きたては皮がパリッと香ばしく、中から熱々の肉汁があふれる、バザールの人気軽食です。"},
 {country:"ポーランド",name:"ピエロギ",flag:"🇵🇱",img:"/gyoza/assets/img/pierogi.jpg",price:"680円",tag1:"茹で→焼き",tag2:"サワークリーム",
  desc:"ポーランドの家庭で受け継がれる半月形の包み。定番「ルスキエ」はじゃがいもと白チーズ、炒め玉ねぎの具で、茹でてバター玉ねぎとサワークリームを添えます。クリスマスイブには肉を使わない、ザワークラウトときのこの具が定番です。"},
 {country:"キプロス",name:"ラビオレス",flag:"🇨🇾",img:"/gyoza/assets/img/cyprus-halloumi.jpg",price:"780円",tag1:"茹で",tag2:"チーズたっぷり",
  desc:"ヴェネツィア時代の名残とされるキプロスの包みパスタ。すりおろしたハルーミチーズと卵、乾燥ミントを包み、鶏スープで茹で上げます。仕上げにもハルーミとミントをたっぷりかける、島の伝統の味です。"},
 {country:"アゼルバイジャン",name:"デュシュバラ",flag:"🇦🇿",img:"/gyoza/assets/img/azerbaijan-dushbara.jpg",price:"620円",tag1:"スープ",tag2:"小さい包み",
  desc:"首都バクーを中心に愛されるスープ餃子。羊肉と玉ねぎを爪先ほどの小ささに包み、澄んだスープで煮上げます。乾燥ミントを散らし、にんにく酢を好みで加えると味がきりっと締まります。"},
 {country:"カザフスタン",name:"マンティ",flag:"🇰🇿",img:"/gyoza/assets/img/kazakh-manty.jpg",price:"680円",tag1:"蒸し",tag2:"サワークリーム添え",
  desc:"中央アジア一帯の大きな蒸し餃子を、カザフスタンでは羊肉や牛肉と玉ねぎ、季節にはかぼちゃで包みます。段重ねの蒸し器でふっくら蒸し、バターやサワークリーム、ヨーグルトソースで。手で持って肉汁ごとどうぞ。"},
 {country:"バルカ共和国（架空）",name:"VIVAN（ヴィヴァン）",flag:"🏳️",img:"/gyoza/assets/img/balka-vivan.jpg",price:"680円",tag1:"番外編",tag2:"地図にない国",
  desc:"小さな包みにヨーグルトと赤いソース。バルカ共和国は地図にありませんが、味は本物です。"},
 {country:"グンマー帝国（架空）",name:"グンマー帝国餃子",flag:"🏯",img:"/gyoza/assets/img/gunma-empire.jpg",price:"680円",tag1:"番外編",tag2:"大ぶり・豪快",
  desc:"キャベツたっぷり、下仁田ねぎの甘み、こんにゃくの歯ごたえ。帝国らしく大ぶりな一皿です。"},
 {country:"南の島",name:"島んちゅ餃子",flag:"🌺",img:"/gyoza/assets/img/shimanchu-goya.jpg",price:"580円",tag1:"番外編",tag2:"ゴーヤ入り",
  desc:"ゴーヤの苦みがクセになる、当店の創作番外編。南の島を思い浮かべて作りました。暑い日に冷たいお茶と一緒にどうぞ。"},
 {country:"韓国",name:"マンドゥ",flag:"🇰🇷",img:"/gyoza/assets/img/mandu.jpg",price:"620円",tag1:"蒸し",tag2:"豆腐・春雨入り",
  desc:"中国の饅頭に由来し、韓国で育った包み。豚肉に豆腐、白菜やキムチ、春雨をバランスよく包み、醤油と酢のつけだれ「チョガンジャン」でどうぞ。旧正月ソルラルには、餅と一緒にスープで食べるトックマンドゥグクが定番です。"}
];
function dayIndex(d){const start=new Date(d.getFullYear(),0,0);return Math.floor((d-start)/864e5)}
const now=new Date();
const today=COUNTRIES[dayIndex(now)%COUNTRIES.length];
const youbi="日月火水木金土"[now.getDay()];
document.getElementById("todayDate").textContent=
  `${now.getMonth()+1}月${now.getDate()}日（${youbi}）の今日の国`;
document.getElementById("todayName").textContent=`${today.country} ― ${today.name}`;
document.getElementById("todayDesc").textContent=today.desc;
document.getElementById("todayPrice").innerHTML=`${today.price} <small>税込・今日の国限定</small>`;
document.getElementById("todayTag1").textContent=today.tag1;
document.getElementById("todayTag2").textContent=today.tag2;
document.getElementById("todayImg").src=today.img;
document.getElementById("todayImg").alt=`${today.country}の${today.name}`;
document.getElementById("chipFlag").textContent=today.flag;
document.getElementById("chipText").textContent=`${today.country}の${today.name}`;
const week=document.getElementById("weekList");
for(let i=0;i<7;i++){
  const d=new Date(now.getFullYear(),now.getMonth(),now.getDate()+i);
  const c=COUNTRIES[dayIndex(d)%COUNTRIES.length];
  const s=document.createElement("span");
  if(i===0)s.className="on";
  s.textContent=`${d.getMonth()+1}/${d.getDate()}（${"日月火水木金土"[d.getDay()]}）${i===0?"今日":c.country}`;
  week.appendChild(s);
}
const grid=document.getElementById("worldGrid");
COUNTRIES.filter(c=>!c.country.includes("架空")&&c.country!=="南の島").forEach(c=>{
  const el=document.createElement("article");
  el.className="card rv";
  el.innerHTML=`<img src="${c.img}" alt="${c.country}の${c.name}" loading="lazy">
    <div class="body"><div class="country">${c.country}</div><h3>${c.name}</h3>
    <p>${c.desc}</p><div class="price">${c.price} <small>税込・今日の国限定</small></div>
    <span class="tag">${c.tag1}</span><span class="tag">${c.tag2}</span></div>`;
  grid.appendChild(el);
});
const EXTRA_WORLD=[
 {country:"中国",name:"羽根つき焼き餃子",img:"/gyoza/assets/img/china-hanetsuki.jpg",price:"480円",tag1:"看板",tag2:"毎日あります",
  desc:"餃子の本場・中国の北方では水餃子が中心で、春節には銀の延べ棒に似た形から富を願う縁起物として年越しに食べます。焼き餃子は「鍋貼」と呼ばれ、羽根つきは日本で育った焼き方です。当店の看板として毎日焼いています。黒酢や辣油でどうぞ。"},
 {country:"タイ",name:"カノム・ジープ",img:"/gyoza/assets/img/thai-dumpling.jpg",price:"680円",tag1:"蒸し",tag2:"ときどき登場",
  desc:"中国系の焼売がタイで定着した蒸し点心。豚肉と海老に、パクチーの根・にんにく・白胡椒の香りを効かせました。にんにく油と揚げにんにくをのせ、甘酸っぱく辛い醤油だれでどうぞ。"},
 {country:"イタリア",name:"ラビオリ",img:"/gyoza/assets/img/ravioli.jpg",price:"780円",tag1:"茹で",tag2:"ときどき登場",
  desc:"中世の北イタリアで育ち、14世紀の文献にも登場する包みパスタ。リコッタチーズとほうれん草、肉など具は地域ごとに変わります。バターとセージのソースやトマトソースで、餃子の親戚に会いに来てください。"}
];
EXTRA_WORLD.forEach(c=>{
  const el=document.createElement("article");
  el.className="card rv";
  el.innerHTML=`<img src="${c.img}" alt="${c.country}の${c.name}" loading="lazy">
    <div class="body"><div class="country">${c.country}</div><h3>${c.name}</h3>
    <p>${c.desc}</p><div class="price">${c.price} <small>税込</small></div>
    <span class="tag">${c.tag1}</span><span class="tag">${c.tag2}</span></div>`;
  grid.appendChild(el);
});
const tickItems=COUNTRIES.map(c=>`${c.country}の${c.name}`).join("　🥟　")+"　🥟　";
document.getElementById("ticker").textContent=tickItems+tickItems;
document.querySelectorAll("[data-band]").forEach(track=>{
  const files=track.dataset.band.split(",");
  [...files,...files].forEach(f=>{
    const im=document.createElement("img");im.src="/gyoza/assets/img/"+f;im.alt="";im.loading="lazy";track.appendChild(im);
  });
});
const io=new IntersectionObserver(es=>{
  es.forEach(e=>{e.target.classList.toggle("in",e.isIntersecting)});
},{threshold:.12});
document.querySelectorAll(".rv").forEach(el=>io.observe(el));
const modal=document.getElementById("contactModal");
/* トップ・都道府県ページは共通モーダル（contact-modal.js）側が担当し、
   このファイルのフォームは無い。その場合はここを素通りする。 */
function openModal(){if(!modal)return;modal.classList.add("open");document.body.style.overflow="hidden"}
function closeModal(){if(!modal)return;modal.classList.remove("open");document.body.style.overflow="";
  setTimeout(()=>{document.getElementById("contactForm").style.display="";
    document.getElementById("contactDone").style.display="none"},250)}
document.querySelectorAll("[data-open-contact]").forEach(b=>b.addEventListener("click",openModal));
document.querySelectorAll("[data-close-contact]").forEach(b=>b.addEventListener("click",closeModal));
if(modal)modal.addEventListener("click",e=>{if(e.target===modal)closeModal()});
document.addEventListener("keydown",e=>{if(e.key==="Escape")closeModal()});
const contactForm=document.getElementById("contactForm");
if(contactForm)contactForm.addEventListener("submit",e=>{
  e.preventDefault();
  const f=e.target;
  const ok=f.name.value.trim()&&/.+@.+\..+/.test(f.email.value)&&f.message.value.trim();
  const err=document.getElementById("contactErr");
  if(!ok){err.textContent="お名前・メールアドレス・メッセージを入力してください。";err.style.display="block";return}
  err.style.display="none";
  const btn=f.querySelector('button[type="submit"]');btn.disabled=true;
  fetch("https://dx-taro.web.app/api/v1/public/site-contact",{
    method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({source:"gyoza",name:f.name.value.trim(),email:f.email.value.trim(),
      message:"【"+document.body.dataset.store+"へのお問い合わせ】\n種類："+f.kind.value+"\n\n"+f.message.value.trim(),
      website:""})
  }).then(res=>{
    if(!res.ok)throw new Error("send failed");
    window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"generate_lead",contact_source:"gyoza"});
    f.style.display="none";
    document.getElementById("contactDone").style.display="block";
    setTimeout(closeModal,2600);
  }).catch(()=>{
    err.textContent="送信に失敗しました。時間をおいてもう一度お試しください。";err.style.display="block";
  }).then(()=>{btn.disabled=false});
});

/* 餃子スクラブ: 湯気→羽根が剥がれる→箸で持ち上げ→ヒーロー画像で着地。スクラブ中はヘッダーを隠す */
(function(){
  var sec=document.getElementById('gyozaScrub'); if(!sec) return;
  var imgs=sec.querySelectorAll('.frame img'), phases=sec.querySelectorAll('.phase'),
      steam=sec.querySelector('.steam'), puffs=steam.querySelectorAll('i'),
      rail=sec.querySelector('.rail i'), hint=sec.querySelector('.scrollhint'),
      landing=sec.querySelector('.hero-landing'), copyBox=sec.querySelector('.copy');
  function clamp(v){return Math.max(0,Math.min(1,v));}
  function seg(p,a,b){return clamp((p-a)/(b-a));}
  function ease(v){return v*v*(3-2*v);}
  function render(){
    var r=sec.getBoundingClientRect(), total=sec.offsetHeight-window.innerHeight;
    var p=total>0?clamp(-r.top/total):0;
    var a=ease(seg(p,.16,.32)), b=ease(seg(p,.42,.58)), c=ease(seg(p,.68,.86));
    // 1: 湯気の鉄板へ寄る / 2: ヘラで浮く / 3: 羽根のアップ / 4: ヒーロー画像で着地
    imgs[0].style.opacity=1-a;
    imgs[0].style.transform='scale('+(1.01+p*.07)+')';
    imgs[1].style.opacity=a*(1-b);
    imgs[1].style.transform='scale('+(1.08-a*.04+b*.03)+')';
    imgs[2].style.opacity=b*(1-c);
    imgs[2].style.transform='scale('+(1.10-b*.06+c*.02)+')';
    imgs[3].style.opacity=c;
    imgs[3].style.transform='scale('+(1.06-c*.06)+')';
    var land=ease(seg(p,.78,.93));
    landing.style.opacity=land;
    landing.style.transform='translateY('+((1-land)*22)+'px)';
    landing.style.pointerEvents=land>.5?'auto':'none';
    copyBox.style.opacity=1-ease(seg(p,.66,.80));
    
    var steamAmt=Math.sin(Math.min(1,p*1.08)*Math.PI);
    steam.style.opacity=(steamAmt*.5*(1-b)*(1-c)).toFixed(3);
    steam.style.transform='translateY('+(-p*16)+'%) scale('+(1+p*.22)+')';
    puffs.forEach(function(el,i){
      var sway=Math.sin(p*9+i*1.7)*7;
      el.style.transform='translate('+sway+'%,'+(-p*(18+i*4))+'%) scale('+(.82+p*.55)+') rotate('+(sway*.7)+'deg)';
      el.style.opacity=.48+steamAmt*.52;
    });
    var vals=[1-ease(seg(p,.14,.26)), ease(seg(p,.20,.32))*(1-ease(seg(p,.38,.48))), ease(seg(p,.46,.58))*(1-ease(seg(p,.66,.78)))];
    phases.forEach(function(el,i){el.style.opacity=vals[i];el.style.transform='translateY('+((1-vals[i])*18)+'px)';});
    rail.style.width=(p*100)+'%';
    hint.style.opacity=1-seg(p,0,.12);
    // スクラブ中はヘッダーを隠し、過ぎたら戻す
    document.body.classList.toggle('scrubbing', r.bottom>120);
  }
  var ticking=false;
  function queue(){if(!ticking){ticking=true;requestAnimationFrame(function(){render();ticking=false;});}}
  addEventListener('scroll',queue,{passive:true}); addEventListener('resize',queue); render();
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
      var y=claim.getBoundingClientRect().top+window.scrollY-16;
      window.scrollTo({top:y,behavior:'instant'});
    };
    jump(); setTimeout(jump,350); setTimeout(jump,900);
  });
})();
