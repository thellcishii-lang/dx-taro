/* 市町村ページ専用（トップ・都道府県・ビジネス視点では何もしない） */
(function(){
if(!document.getElementById('scrub'))return;

const IMG={hero:"https://dx-taro.com/kushiyaki/assets/img/hero.jpg?v=20261223",grill:"https://dx-taro.com/kushiyaki/assets/img/grill.jpg?v=20261223",platter:"https://dx-taro.com/kushiyaki/assets/img/platter.jpg?v=20261223",counter:"https://dx-taro.com/kushiyaki/assets/img/counter.jpg?v=20261223"};
// photo strip
const strip=document.getElementById('strip');
[IMG.hero,IMG.grill,IMG.platter,IMG.counter,IMG.hero,IMG.grill,IMG.platter,IMG.counter].forEach((s,i)=>{
 const f=document.createElement('figure');const im=document.createElement('img');im.loading='lazy';im.decoding='async';im.src=s;im.alt='';
 im.style.objectPosition=['center','center 30%','center 20%','center'][i%4];f.appendChild(im);if(strip)strip.appendChild(f);});
// embers
const cv=document.getElementById('embers'),ctx=cv.getContext('2d');let W,H,ps=[];
function resize(){W=cv.width=cv.offsetWidth;H=cv.height=cv.offsetHeight}
resize();addEventListener('resize',resize);
for(let i=0;i<70;i++)ps.push({x:Math.random(),y:Math.random(),r:Math.random()*2.2+.6,s:Math.random()*.0016+.0006,sw:Math.random()*6.28});
(function tick(t){ctx.clearRect(0,0,W,H);ps.forEach(p=>{p.y-=p.s;p.x+=Math.sin(t/900+p.sw)*.0004;if(p.y<-.02){p.y=1.02;p.x=Math.random()}
 ctx.beginPath();ctx.arc(p.x*W,p.y*H,p.r,0,6.28);ctx.fillStyle='rgba(255,'+(140+Math.random()*60|0)+',60,.85)';ctx.shadowColor='#ff7a2a';ctx.shadowBlur=8;ctx.fill()});
 requestAnimationFrame(tick)})(0);
// scrub
const scrub=document.getElementById('scrub'),frames=[...scrub.querySelectorAll('.frame')],phases=[...scrub.querySelectorAll('.phase')],rail=document.getElementById('railFill');
const platterBg=document.getElementById('platterBg'),platterImg=platterBg.querySelector('img'),wrapSec=document.getElementById('wrap'),todaySec=document.getElementById('world'),counterSec=document.getElementById('counter'),counterImg=document.querySelector('#parallaxPh img');
function onScroll(){
 const r=scrub.getBoundingClientRect(),total=scrub.offsetHeight-innerHeight*2;
 const p=Math.min(1,Math.max(0,-r.top/total));rail.style.height=(p*100)+'%';
 const clamp01=v=>Math.min(1,Math.max(0,v));
 // after the scrub lands on the platter, it keeps slowly zooming in while the cream covers it and beyond
 const coverP=clamp01((-r.top-total)/innerHeight);
 const beyondCover=Math.max(0,-r.top-total-innerHeight);
 const platterZoom=1.09+coverP*.06+Math.min(.08,beyondCover/innerHeight*.008);
 platterImg.style.transform='scale('+platterZoom+')';
 const tr=todaySec.getBoundingClientRect(),wr=wrapSec.getBoundingClientRect();
 const creamVisible=(tr.bottom>0&&tr.top<innerHeight)||(wr.bottom>0&&wr.top<innerHeight);
 platterBg.style.opacity=(coverP>0&&creamVisible)?'1':'0';
 const phaseOpacity=(i,local)=>{
  const fadeIn=i===0?1:clamp01((local+.18)/.18);
  const fadeOut=i===phases.length-1?1:clamp01((1-local)/.18);
  return Math.min(fadeIn,fadeOut)};
 frames.forEach((f,i)=>{const local=p*frames.length-i;
  f.style.opacity=phaseOpacity(i,local);
  f.querySelector('img').style.transform='scale('+(i===frames.length-1?1.03+clamp01(local)*.06+coverP*.06:1.18-clamp01(local)*.18)+')'});
 phases.forEach((ph,i)=>{const local=p*phases.length-i;const o=phaseOpacity(i,local);
  ph.style.opacity=o;ph.style.visibility=o>.01?'visible':'hidden';
  ph.style.transform='translateY('+((1-o)*24)+'px)'});
 const cr=counterSec.getBoundingClientRect();
 const cp=clamp01((innerHeight-cr.top)/(innerHeight+cr.height));
 // counter photo only: slowly keeps zooming in as you scroll through the section
 counterImg.style.transform='scale('+(1.05+cp*.18)+')';
}
let scrollTick=false;function requestScroll(){if(!scrollTick){scrollTick=true;requestAnimationFrame(()=>{scrollTick=false;onScroll()})}}
addEventListener('scroll',requestScroll,{passive:true});addEventListener('resize',requestScroll);onScroll();
// reveal
const io=('IntersectionObserver' in window)?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.05,rootMargin:'0px 0px -4% 0px'}):{observe:el=>el.classList.add('on')};
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
// world lineup: every country, every day
const LINEUP=[
 {c:"日本",n:"ねぎま串",d:"看板のねぎまを塩でもタレでも。鶏の脂と長ねぎの甘み、備長炭の香りが真っ直ぐ届きます。",p:"760円",sal:"キャベツと大葉のサラダ",sau:"自家製焼き鳥タレ／柚子胡椒",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-negima.jpg?v=20261223",pos:"center"},
 {c:"トルコ",n:"シシケバブ",d:"羊肉をスパイスとヨーグルトに漬け込み、炭火で香ばしく。トルコの串焼きの王様です。",p:"980円",sal:"チョバンサラダ（トマトときゅうり）",sau:"ヨーグルトガーリックソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-sis.jpg?v=20261223",pos:"center"},
 {c:"タイ",n:"サテ",d:"ココナッツミルクとターメリックに漬けた鶏串に、濃厚なピーナッツソースをたっぷり。",p:"880円",sal:"ソムタム風・青パパイヤのサラダ",sau:"ピーナッツソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-satay.jpg?v=20261223",pos:"center"},
 {c:"ブラジル",n:"シュラスコ串",d:"岩塩だけで焼き上げる牛串。豪快な肉の旨みを、チミチュリソースでどうぞ。",p:"1,180円",sal:"ヴィナグレッチ（トマトと玉ねぎ）",sau:"チミチュリソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-churrasco.jpg?v=20261223",pos:"center"},
 {c:"韓国",n:"タッコチ",d:"甘辛いコチュジャンダレを重ね塗り。屋台の味を炭火で仕上げました。",p:"880円",sal:"チョレギサラダとサンチュ",sau:"コチュジャンマヨソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-dakkochi.jpg?v=20261223",pos:"center"},
 {c:"インド",n:"タンドリー串",d:"ヨーグルトと十種のスパイスに一晩漬けた鶏串。焼きたての香りがたまりません。",p:"980円",sal:"カチュンバル（トマト・玉ねぎ・きゅうり）",sau:"ミントチャツネとライタ",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-tandoori.jpg?v=20261223",pos:"center"},
 {c:"スペイン",n:"ピンチョス串",d:"パプリカとオリーブオイルでマリネした豚串。ワインにもビールにも合います。",p:"920円",sal:"トマトとオリーブのサラダ",sau:"アリオリソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-pinchos.jpg?v=20261223",pos:"center"},
 {c:"ギリシャ",n:"スブラキ",d:"レモンとオレガノでマリネした豚串。爽やかな酸味で何本でもいけます。",p:"920円",sal:"ギリシャサラダ（フェタチーズ）",sau:"ザジキ（ヨーグルトときゅうり）",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-souvlaki.jpg?v=20261223",pos:"center"},
 {c:"中国",n:"羊肉串",d:"クミンと唐辛子をたっぷり振った羊串。ビールが止まらなくなる屋台の味です。",p:"980円",sal:"きゅうりの花椒和え",sau:"黒酢辣油ソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-yangrou.jpg?v=20261223",pos:"center"},
 {c:"ベトナム",n:"ネムルイ",d:"レモングラスを効かせた豚つくね串。ハーブと一緒にどうぞ。",p:"880円",sal:"ハーブと大根・人参のなます",sau:"ヌクチャム",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-nemlui.jpg?v=20261223",pos:"center"},
 {c:"ペルー",n:"アンティクーチョ",d:"唐辛子とビネガーに漬けた牛串。南米の炭火の香りがします。",p:"1,080円",sal:"サルサ・クリオージャ（赤玉ねぎ）",sau:"アヒ・アマリージョソース",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-anticucho.jpg?v=20261223",pos:"center"},
 {c:"フィリピン",n:"バーベキュー串",d:"甘い醤油ダレに漬けた豚串。炭火で焦がしたタレの香りが食欲をそそります。",p:"880円",sal:"アチャラ（青パパイヤの酢漬け）",sau:"スカ（酢・にんにく・唐辛子）",img:"https://dx-taro.com/kushiyaki/assets/img/skewer-pinoybbq.jpg?v=20261223",pos:"center"}];
document.getElementById('lineup').innerHTML=LINEUP.map(x=>
 '<article class="lcard rv"><div class="ph"><img loading="lazy" decoding="async" src="'+x.img+'" alt="'+(document.querySelector('.kick')?document.querySelector('.kick').textContent.replace(/の串焼き専門店$/,''):'')+'で楽しめる'+x.n+'" style="object-position:'+x.pos+'"></div><div class="body"><div class="country">'+x.c+'</div><h3>'+x.n+'</h3><p>'+x.d+'</p><div class="pair"><div><span>サラダ</span><b>'+x.sal+'</b></div><div><span>ソース</span><b>'+x.sau+'</b></div></div><div class="price">'+x.p+' <small>2本セット・サラダ付き・税込</small></div></div></article>').join('');
document.querySelectorAll('#lineup .rv').forEach(el=>io.observe(el));
// wrap chooser
const combo=document.getElementById('combo');
function setWrap(btn){document.querySelectorAll('.wrapcard').forEach(b=>b.classList.toggle('on',b===btn));
 combo.innerHTML='包みは <b>'+btn.dataset.name+'</b>。'+btn.dataset.note+' どの包みでも値段は同じ、サラダとソースは串の国に合わせて付きます。';}
document.querySelectorAll('.wrapcard').forEach(b=>b.addEventListener('click',()=>setWrap(b)));
setWrap(document.querySelector('.wrapcard.on'));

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
})();

/* 先着チップ: ヒーローを過ぎてヘッダーが出たら、ヘッダーの下に隙間を開けて付いてくる */
(function(){
  var chip=document.querySelector('.claim-chip');
  if(!chip) return;
  var header=document.querySelector('header');
  var hero=document.querySelector('.hero, #gyozaScrub, #scrub');
  var parent=chip.parentElement, reserved=false;
  var placeholder=document.createComment('dx-chip-home');
  var homeLeft=null;
  function render(){
    var follow = hero ? hero.getBoundingClientRect().bottom<=120 : true;
    if(!follow){ homeLeft=chip.getBoundingClientRect().left; }
    else if(homeLeft===null){ homeLeft=chip.getBoundingClientRect().left; }
    if(homeLeft!==null){
      var maxLeft=Math.max(8,window.innerWidth-chip.offsetWidth-8);
      document.documentElement.style.setProperty('--dx-chip-left',Math.min(homeLeft,maxLeft)+'px');
    }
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
