const COUNTRIES=[
 {country:"ネパール",name:"モモ",ingredient:"豚肉",flag:"🇳🇵",img:"/gyoza/assets/img/momo.jpg",price:"620円",tag1:"蒸し／焼き蒸し",tag2:"アチャール添え",
  desc:"チベット文化圏で生まれ、ネパールの国民食になった包み。肉の旨味とスパイスに、トマトとゴマの辛いソース「アチャール」が決め手。蒸しは柔らかくジューシー、底をカリッと焼いて蒸す「コテイ」は香ばしさが加わります。"},
 {country:"モンゴル",name:"ボーズ",ingredient:"羊肉",flag:"🇲🇳",img:"/gyoza/assets/img/mongolia-buuz.jpg",price:"680円",tag1:"蒸し",tag2:"肉汁じゅわっと",
  desc:"モンゴルを代表する蒸し餃子。羊肉や牛肉と玉ねぎをもちっとした皮で包み、塩・コショウでシンプルに。噛むと熱々の肉汁があふれるので、たれをつけず蒸したてをそのままどうぞ。旧正月（ツァガーン・サル）やお祝いの席の定番です。"},
 {country:"コロンビア",name:"エンパナーダ",ingredient:"じゃがいも",flag:"🇨🇴",img:"/gyoza/assets/img/colombia-empanada.jpg",price:"580円",tag1:"揚げ",tag2:"ピリ辛アヒソース",
  desc:"スペインから伝わった包み料理が、コロンビアではとうもろこし粉の生地になりました。牛肉とじゃがいも、炒め玉ねぎとトマトの具を半月形に包んで揚げる、屋台の国民的軽食です。酢と香味野菜の爽やかなピリ辛ソース「アヒ」とライムでどうぞ。"},
 {country:"ウズベキスタン",name:"サムサ",ingredient:"玉ねぎ",flag:"🇺🇿",img:"/gyoza/assets/img/uzbek-samsa.jpg",price:"680円",tag1:"窯焼き",tag2:"羊肉・玉ねぎ",
  desc:"粘土の窯タンドールの内壁に貼り付けて焼く、ウズベキスタンの包みパイ。手切り羊肉とたっぷりの玉ねぎをクミンと黒胡椒で味付けし、三角形に包んで黒ごまを振ります。焼きたては皮がパリッと香ばしく、中から熱々の肉汁があふれる、バザールの人気軽食です。"},
 {country:"ポーランド",name:"ピエロギ",ingredient:"じゃがいも",flag:"🇵🇱",img:"/gyoza/assets/img/pierogi.jpg",price:"680円",tag1:"茹で→焼き",tag2:"サワークリーム",
  desc:"ポーランドの家庭で受け継がれる半月形の包み。定番「ルスキエ」はじゃがいもと白チーズ、炒め玉ねぎの具で、茹でてバター玉ねぎとサワークリームを添えます。クリスマスイブには肉を使わない、ザワークラウトときのこの具が定番です。"},
 {country:"キプロス",name:"ラビオレス",ingredient:"ハルーミチーズ",flag:"🇨🇾",img:"/gyoza/assets/img/cyprus-halloumi.jpg",price:"780円",tag1:"茹で",tag2:"チーズたっぷり",
  desc:"ヴェネツィア時代の名残とされるキプロスの包みパスタ。すりおろしたハルーミチーズと卵、乾燥ミントを包み、鶏スープで茹で上げます。仕上げにもハルーミとミントをたっぷりかける、島の伝統の味です。"},
 {country:"アゼルバイジャン",name:"デュシュバラ",ingredient:"羊肉",flag:"🇦🇿",img:"/gyoza/assets/img/azerbaijan-dushbara.jpg",price:"620円",tag1:"スープ",tag2:"小さい包み",
  desc:"首都バクーを中心に愛されるスープ餃子。羊肉と玉ねぎを爪先ほどの小ささに包み、澄んだスープで煮上げます。乾燥ミントを散らし、にんにく酢を好みで加えると味がきりっと締まります。"},
 {country:"カザフスタン",name:"マンティ",ingredient:"かぼちゃ",flag:"🇰🇿",img:"/gyoza/assets/img/kazakh-manty.jpg",price:"680円",tag1:"蒸し",tag2:"サワークリーム添え",
  desc:"中央アジア一帯の大きな蒸し餃子を、カザフスタンでは羊肉や牛肉と玉ねぎ、季節にはかぼちゃで包みます。段重ねの蒸し器でふっくら蒸し、バターやサワークリーム、ヨーグルトソースで。手で持って肉汁ごとどうぞ。"},
 {country:"バルカ共和国（架空）",name:"VIVAN（ヴィヴァン）",ingredient:"ヨーグルト",flag:"🏳️",img:"/gyoza/assets/img/balka-vivan.jpg",price:"680円",tag1:"番外編",tag2:"地図にない国",
  desc:"小さな包みにヨーグルトと赤いソース。バルカ共和国は地図にありませんが、味は本物です。"},
 {country:"グンマー帝国（架空）",name:"グンマー帝国餃子",ingredient:"下仁田ねぎ",flag:"🏯",img:"/gyoza/assets/img/gunma-empire.jpg",price:"680円",tag1:"番外編",tag2:"大ぶり・豪快",
  desc:"キャベツたっぷり、下仁田ねぎの甘み、こんにゃくの歯ごたえ。帝国らしく大ぶりな一皿です。"},
 {country:"南の島",name:"島んちゅ餃子",ingredient:"ゴーヤ",flag:"🌺",img:"/gyoza/assets/img/shimanchu-goya.jpg",price:"580円",tag1:"番外編",tag2:"ゴーヤ入り",
  desc:"ゴーヤの苦みがクセになる、当店の創作番外編。南の島を思い浮かべて作りました。暑い日に冷たいお茶と一緒にどうぞ。"},
 {country:"韓国",name:"マンドゥ",ingredient:"白菜",flag:"🇰🇷",img:"/gyoza/assets/img/mandu.jpg",price:"620円",tag1:"蒸し",tag2:"豆腐・春雨入り",
  desc:"中国の饅頭に由来し、韓国で育った包み。豚肉に豆腐、白菜やキムチ、春雨をバランスよく包み、醤油と酢のつけだれ「チョガンジャン」でどうぞ。旧正月ソルラルには、餅と一緒にスープで食べるトックマンドゥグクが定番です。"}
];
const CITY_SHORT=(document.body&&document.body.dataset.cityShort)||"";
function gyozaAlt(c){return CITY_SHORT?`${CITY_SHORT}で仕入れた${c.ingredient||"具"}を使った${c.name}`:`${c.country}の${c.name}`}
function dayIndex(d){const start=new Date(d.getFullYear(),0,0);return Math.floor((d-start)/864e5)}
const now=new Date();
const today=COUNTRIES[dayIndex(now)%COUNTRIES.length];
const youbi="日月火水木金土"[now.getDay()];
const setText=(id,v)=>{const el=document.getElementById(id);if(el)el.textContent=v};
setText("todayDate",`${now.getMonth()+1}月${now.getDate()}日（${youbi}）の今日の国`);
setText("todayName",`${today.country} ― ${today.name}`);
setText("todayDesc",today.desc);
{const el=document.getElementById("todayPrice");if(el)el.innerHTML=`${today.price} <small>税込・今日の国限定</small>`;}
setText("todayTag1",today.tag1);
setText("todayTag2",today.tag2);
{const el=document.getElementById("todayImg");if(el){el.src=today.img;el.alt=gyozaAlt(today);}}
setText("chipFlag",today.flag);
setText("chipText",`${today.country}の${today.name}`);
const week=document.getElementById("weekList");
for(let i=0;i<7;i++){
  const d=new Date(now.getFullYear(),now.getMonth(),now.getDate()+i);
  const c=COUNTRIES[dayIndex(d)%COUNTRIES.length];
  const s=document.createElement("span");
  if(i===0)s.className="on";
  s.textContent=`${d.getMonth()+1}/${d.getDate()}（${"日月火水木金土"[d.getDay()]}）${i===0?"今日":c.country}`;
  if(week)week.appendChild(s);
}
const grid=document.getElementById("worldGrid");
COUNTRIES.filter(c=>!c.country.includes("架空")&&c.country!=="南の島").forEach(c=>{
  const el=document.createElement("article");
  el.className="card rv";
  el.innerHTML=`<img src="${c.img}" alt="${gyozaAlt(c)}" loading="lazy">
    <div class="body"><div class="country">${c.country}</div><h3>${c.name}</h3>
    <p>${c.desc}</p><div class="price">${c.price} <small>税込・今日の国限定</small></div>
    <span class="tag">${c.tag1}</span><span class="tag">${c.tag2}</span></div>`;
  if(grid)grid.appendChild(el);
});
const EXTRA_WORLD=[
 {country:"中国",name:"羽根つき焼き餃子",ingredient:"キャベツ",img:"/gyoza/assets/img/china-hanetsuki.jpg",price:"480円",tag1:"看板",tag2:"毎日あります",
  desc:"餃子の本場・中国の北方では水餃子が中心で、春節には銀の延べ棒に似た形から富を願う縁起物として年越しに食べます。焼き餃子は「鍋貼」と呼ばれ、羽根つきは日本で育った焼き方です。当店の看板として毎日焼いています。黒酢や辣油でどうぞ。"},
 {country:"タイ",name:"カノム・ジープ",ingredient:"海老",img:"/gyoza/assets/img/thai-dumpling.jpg",price:"680円",tag1:"蒸し",tag2:"ときどき登場",
  desc:"中国系の焼売がタイで定着した蒸し点心。豚肉と海老に、パクチーの根・にんにく・白胡椒の香りを効かせました。にんにく油と揚げにんにくをのせ、甘酸っぱく辛い醤油だれでどうぞ。"},
 {country:"イタリア",name:"ラビオリ",ingredient:"ほうれん草",img:"/gyoza/assets/img/ravioli.jpg",price:"780円",tag1:"茹で",tag2:"ときどき登場",
  desc:"中世の北イタリアで育ち、14世紀の文献にも登場する包みパスタ。リコッタチーズとほうれん草、肉など具は地域ごとに変わります。バターとセージのソースやトマトソースで、餃子の親戚に会いに来てください。"}
];
EXTRA_WORLD.forEach(c=>{
  const el=document.createElement("article");
  el.className="card rv";
  el.innerHTML=`<img src="${c.img}" alt="${gyozaAlt(c)}" loading="lazy">
    <div class="body"><div class="country">${c.country}</div><h3>${c.name}</h3>
    <p>${c.desc}</p><div class="price">${c.price} <small>税込</small></div>
    <span class="tag">${c.tag1}</span><span class="tag">${c.tag2}</span></div>`;
  if(grid)grid.appendChild(el);
});
const tickItems=COUNTRIES.map(c=>`${c.country}の${c.name}`).join("　🥟　")+"　🥟　";
setText("ticker",tickItems+tickItems);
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
/* 問い合わせは共通モーダル（/assets/contact-modal.js）が担当 */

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
