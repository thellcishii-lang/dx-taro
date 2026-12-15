#!/usr/bin/env python3
# じぶんでサイト作成 機能ページ生成器
# builder/features/index.html（機能一覧）＋ builder/features/<slug>/index.html（各機能）
# 共有CSS/JS: builder/features/assets/features.css / features.js
import html, os

ROOT = os.path.join(os.path.dirname(__file__), "..", "builder", "features")
BASE = "https://dx-taro.com/builder/features"

CSS = r"""
:root{--bg:#fff;--soft:#f5f8fa;--tint:#eef6f4;--ink:#16211f;--ink2:#43534f;--ink3:#7b8b87;--line:#e2eae7;--teal:#0d9488;--deep:#0f766e;--orange:#ff5a00;--r:20px;--shadow:0 18px 50px rgba(13,60,54,.10);--font:"Zen Kaku Gothic New","Hiragino Kaku Gothic ProN","Yu Gothic UI",sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-weight:500;line-height:1.8}
.wrap{max-width:1120px;margin:auto;padding:0 24px}section{padding:72px 0}h1,h2,h3{font-weight:900;line-height:1.35;margin:0}p{margin:0}
header.site{position:sticky;top:0;background:rgba(255,255,255,.94);border-bottom:1px solid var(--line);z-index:10}
.nav{display:flex;align-items:center;gap:22px;padding:14px 0}.logo{font-weight:900;color:var(--ink);text-decoration:none}.logo b{color:var(--orange)}
.nav nav{display:flex;gap:18px;margin-left:auto;font-size:.92rem;font-weight:700}.nav nav a{color:var(--ink);text-decoration:none}
.nav nav a:hover{color:var(--deep)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:12px 30px;border-radius:999px;font-weight:700;text-decoration:none;border:2px solid transparent;cursor:pointer;font-family:var(--font);font-size:1rem}
.primary{background:var(--teal);color:#fff;box-shadow:0 10px 26px rgba(13,148,136,.28)}.primary:hover{background:var(--deep)}
.ghost{background:#fff;color:var(--ink);border-color:var(--line)}.ghost:hover{border-color:var(--teal);color:var(--deep)}
.hero{background:linear-gradient(180deg,#fff,var(--tint));padding:76px 0 60px}
.hero.center{text-align:center}
.eyebrow{color:var(--deep);font-weight:900;letter-spacing:.14em;font-size:.85rem}
h1{font-size:clamp(2rem,5.4vw,3.4rem);margin:14px 0 20px}h1 .o{color:var(--orange)}
.lead{color:var(--ink2);font-size:clamp(1rem,2vw,1.13rem);max-width:780px}
.hero.center .lead{margin:auto}
.pill-note{display:inline-block;margin-top:26px;background:#fff;border:1.5px solid var(--teal);color:var(--deep);font-weight:900;border-radius:999px;padding:8px 22px}
.crumbs{font-size:.88rem;color:var(--ink3);margin-bottom:8px}.crumbs a{color:var(--ink2)}
.toc{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-top:36px}
.toc a{background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 18px;color:var(--ink);text-decoration:none;font-weight:700;font-size:.92rem}
.sec-head{max-width:800px;margin-bottom:40px}.sec-head h2{font-size:clamp(1.7rem,4vw,2.5rem);margin:10px 0 14px}
.sec-head p{color:var(--ink2)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:26px;box-shadow:0 6px 24px rgba(13,60,54,.06)}
a.card{display:block;color:var(--ink);text-decoration:none;transition:transform .18s,border-color .18s}
a.card:hover{transform:translateY(-3px);border-color:var(--teal)}
.card .ic{width:48px;height:48px;border-radius:14px;background:var(--tint);color:var(--deep);display:flex;align-items:center;justify-content:center;font-weight:900;font-size:1.1rem;margin-bottom:14px}
.card h3{font-size:1.12rem;margin-bottom:8px}.card p{color:var(--ink2);font-size:.96rem}
.card .more{color:var(--deep);font-weight:900;font-size:.9rem;margin-top:12px}
.card ul{margin:10px 0 0;padding-left:1.2em;color:var(--ink2);font-size:.93rem}
.tag{display:inline-block;background:#fff3e6;color:#c25e00;border-radius:999px;padding:2px 12px;font-size:.78rem;font-weight:900;vertical-align:middle;margin-left:8px}
.alt{background:var(--soft)}
table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);font-size:.95rem}
th,td{padding:14px 16px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{background:var(--deep);color:#fff}tr:last-child td{border-bottom:0}
.scr{background:#f4f6fa;border:1px solid #dde3ec;border-radius:16px;overflow:hidden;margin-bottom:18px}
.scr-bar{background:#134e4a;color:#fff;padding:11px 16px;font-weight:900;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.scr-bar small{color:#ccfbf1;font-weight:700}.scr-in{padding:16px}
.row{display:flex;justify-content:space-between;gap:12px;background:#fff;border:1px solid #dde3ec;border-radius:12px;padding:12px 14px;margin-bottom:10px;font-size:.94rem}
.amt{color:var(--orange);font-weight:900;white-space:nowrap}
.badge{background:#e7f6ee;color:#0a7d42;border-radius:999px;padding:2px 11px;font-weight:800;font-size:.8rem;white-space:nowrap}
.big{font-size:1.25rem;font-weight:900}.note{color:var(--ink3);font-size:.88rem;margin-top:14px}
.plan td:first-child{font-weight:900}.price{font-weight:900;color:var(--deep);white-space:nowrap}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;counter-reset:st}
.step{background:var(--tint);border-radius:var(--r);padding:26px}
.step b{display:block;font-size:1.05rem;margin-bottom:8px}
.step .no{display:inline-flex;width:34px;height:34px;border-radius:50%;background:var(--teal);color:#fff;font-weight:900;align-items:center;justify-content:center;margin-bottom:12px}
.step p{color:var(--ink2);font-size:.95rem}
.say{background:#fff;border:1.5px dashed var(--teal);border-radius:var(--r);padding:26px}
.say h3{margin-bottom:14px}
.say .bub{display:inline-block;background:var(--tint);border-radius:16px;padding:10px 18px;margin:0 8px 10px 0;font-weight:700;color:var(--ink)}
.prose{max-width:820px}.prose p{color:var(--ink2);margin-bottom:18px}.prose p b{color:var(--ink)}
.cta{background:var(--tint);text-align:center}.cta h2{font-size:clamp(1.8rem,4.4vw,2.7rem);margin-bottom:16px}
.cta .lead{margin:auto}
.cta-btns{margin-top:30px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.pager{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
.pager a{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 22px;color:var(--ink);text-decoration:none;font-weight:700}
.pager a:hover{border-color:var(--teal)}
.pager small{display:block;color:var(--ink3);font-weight:700}
footer{border-top:1px solid var(--line);padding:38px 0;color:var(--ink2);font-size:.92rem}
footer .wrap{display:flex;gap:16px;flex-wrap:wrap;justify-content:space-between}footer a{color:var(--ink2)}
.contact-modal{position:fixed;inset:0;z-index:200;display:none;align-items:center;justify-content:center;background:rgba(22,33,31,.45);padding:20px}
.contact-modal.open{display:flex}
.contact-form{position:relative;width:100%;max-width:640px;max-height:calc(100vh - 40px);overflow-y:auto;background:#fff;border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--shadow);padding:36px}
.contact-close{position:absolute;top:14px;right:14px;width:40px;height:40px;border:1px solid var(--line);background:#fff;border-radius:50%;cursor:pointer;font-size:1.1rem}
.contact-form h3{font-size:1.3rem;margin:0 0 8px;text-align:center}
.contact-lead{color:var(--ink2);margin:0 0 26px;text-align:center;font-size:.95rem}
.contact-form label{display:block;font-weight:700;font-size:.95rem;margin-bottom:22px}
.contact-form input,.contact-form textarea{width:100%;border:1.5px solid var(--line);border-radius:12px;padding:11px 14px;font-family:var(--font);font-size:1rem;margin-top:5px}
.contact-form textarea{min-height:150px;resize:vertical}
.contact-form input:focus,.contact-form textarea:focus{outline:none;border-color:var(--teal)}
.contact-form .btn{width:100%}
.contact-note{margin-top:16px;font-size:.85rem;color:var(--ink3);text-align:center}

/* ---- visual mocks ---- */
.vis{background:linear-gradient(180deg,#fff,var(--tint));border:1px solid var(--line);border-radius:24px;padding:28px;box-shadow:var(--shadow);overflow:hidden}
.vis-cap{text-align:center;color:var(--ink2);font-weight:700;margin-top:16px;font-size:.95rem}
.browser{background:#fff;border:1px solid #dde3ec;border-radius:16px;overflow:hidden;box-shadow:0 10px 30px rgba(13,60,54,.10)}
.browser-bar{background:#eef2f5;padding:9px 14px;display:flex;gap:6px;align-items:center;font-size:.8rem;color:var(--ink3)}
.browser-bar i{width:10px;height:10px;border-radius:50%;background:#cbd5e1;display:inline-block}
.browser-bar .url{background:#fff;border-radius:999px;padding:2px 14px;margin-left:8px}
.mini{padding:22px;position:relative}
.mini h4{margin:0 0 8px;font-size:1.35rem;font-weight:900}
.mini .sub{color:var(--ink2);font-size:.92rem;margin-bottom:16px}
.mini .cta{display:inline-block;background:var(--orange);color:#fff;font-weight:900;border-radius:999px;padding:9px 24px}
.chatbox{position:absolute;right:16px;bottom:16px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:12px 16px;max-width:270px;font-size:.9rem}
.chatbox b{color:var(--deep)}
.bars{display:flex;gap:5px;align-items:flex-end;height:44px}
.bars i{width:13px;border-radius:6px 6px 3px 3px;background:linear-gradient(120deg,#ffa41f,#ff6a00);transform-origin:bottom;animation:barwave 1.6s ease-in-out infinite}
.bars i:nth-child(1){height:20px}.bars i:nth-child(2){height:29px;animation-delay:.18s}
.bars i:nth-child(3){height:38px;animation-delay:.36s}.bars i:nth-child(4){height:44px;animation-delay:.54s}
@keyframes barwave{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.62)}}
.shelf{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.book{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;transition:transform .2s;cursor:pointer}
.book:hover{transform:translateY(-5px) scale(1.04)}
.book .cov{height:86px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:900;font-size:1.05rem;text-align:center;padding:8px}
.book .bt{padding:10px 12px;font-size:.85rem;font-weight:700}
.book .bt small{display:block;color:var(--ink3);font-weight:700}
.flowband{overflow:hidden;white-space:nowrap;padding:10px 0}
.flowband .track{display:inline-block;animation:flow 18s linear infinite}
.flowband .tile{display:inline-flex;width:150px;height:96px;border-radius:14px;margin-right:12px;color:#fff;font-weight:900;align-items:center;justify-content:center;vertical-align:top}
@keyframes flow{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.rangewrap{position:relative}
.rangerect{position:absolute;left:6%;top:16%;width:52%;height:52%;border:3px dashed var(--orange);border-radius:12px;background:rgba(255,90,0,.08);animation:pulse 1.8s ease-in-out infinite}
.rangetag{position:absolute;left:6%;top:8%;background:var(--orange);color:#fff;font-weight:900;font-size:.8rem;border-radius:999px;padding:2px 12px}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.45}}
.wheel{width:150px;height:150px;border-radius:50%;margin:auto;background:conic-gradient(#f43f5e,#f59e0b,#84cc16,#0d9488,#3b82f6,#8b5cf6,#f43f5e);position:relative;animation:spin 14s linear infinite;box-shadow:var(--shadow)}
.wheel::after{content:"";position:absolute;inset:34px;background:#fff;border-radius:50%}
@keyframes spin{to{transform:rotate(360deg)}}
.swatches{display:flex;gap:10px;justify-content:center;margin-top:18px;flex-wrap:wrap}
.swatches i{width:44px;height:44px;border-radius:12px;display:inline-block}
.devices{display:flex;gap:20px;align-items:flex-end;justify-content:center;flex-wrap:wrap}
.dev{border:9px solid #22312e;border-radius:20px;background:#fff;overflow:hidden;box-shadow:var(--shadow)}
.dev .in{padding:14px;font-size:.82rem}
.dev b{display:block;font-size:.95rem;margin-bottom:4px}
.dev .cta{display:inline-block;background:var(--orange);color:#fff;font-weight:900;border-radius:999px;padding:4px 14px;margin-top:8px}
.dev-pc{width:330px}.dev-tab{width:270px}.dev-phone{width:140px;border-radius:26px}
.dev-label{text-align:center;font-weight:900;color:var(--ink2);margin-top:8px;font-size:.88rem}
.timeline{display:flex;gap:0;align-items:stretch;flex-wrap:wrap}
.tl{flex:1;min-width:130px;background:#fff;border:1px solid var(--line);padding:16px;position:relative}
.tl:first-child{border-radius:14px 0 0 14px}.tl:last-child{border-radius:0 14px 14px 0;background:var(--tint)}
.tl b{display:block}.tl small{color:var(--ink3);font-weight:700}
.tl .now{background:var(--teal);color:#fff;border-radius:999px;padding:1px 10px;font-size:.75rem;font-weight:900}
.slots{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.slot{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px}
.slot.trial{border:2px dashed var(--orange)}
.slot .bdg{display:inline-block;border-radius:999px;padding:1px 11px;font-size:.78rem;font-weight:900;background:#e7f6ee;color:#0a7d42}
.slot.trial .bdg{background:#fff3e6;color:#c25e00}
.slot b{display:block;margin:8px 0 4px}.slot p{color:var(--ink2);font-size:.88rem}
.imggrid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.imggrid .im{height:104px;border-radius:14px;color:#fff;font-weight:900;display:flex;align-items:flex-end;padding:10px;font-size:.85rem;transition:transform .2s}
.imggrid .im:hover{transform:scale(1.06)}
.play{width:74px;height:74px;border-radius:50%;background:rgba(255,255,255,.92);display:flex;align-items:center;justify-content:center;margin:auto;font-size:1.6rem;color:var(--orange)}
.doc{background:#fff;border:1px solid var(--line);border-radius:8px;padding:22px;max-width:340px;margin:auto;box-shadow:var(--shadow)}
.doc .ln{height:10px;background:#e2eae7;border-radius:5px;margin:10px 0}
.doc .ln.s{width:55%}.doc .ln.m{width:78%}
.chart{display:flex;gap:10px;align-items:flex-end;height:170px;padding:0 8px}
.chart i{flex:1;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#14b8a6,#0f766e);animation:grow 1.2s ease both;transform-origin:bottom}
.chart i.hot{background:linear-gradient(180deg,#ffa41f,#ff6a00)}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.qrcard{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;max-width:300px;margin:auto;text-align:center;box-shadow:var(--shadow)}
.qr{width:130px;height:130px;margin:12px auto;background:
 repeating-conic-gradient(#16211f 0 25%,#fff 0 50%) 0 0/26px 26px;border:8px solid #fff;outline:2px solid var(--line)}
.gacha{width:150px;height:150px;border-radius:50%;margin:auto;background:radial-gradient(circle at 35% 30%,#fff7ed,#ffedd5);border:4px solid var(--orange);display:flex;align-items:center;justify-content:center;font-size:2.6rem;animation:bob 1.6s ease-in-out infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.inbox .unread{background:#fff7ed;border-color:#fed7aa}
.menutable{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;max-width:520px;margin:auto;box-shadow:var(--shadow)}
.menutable h4{text-align:center;margin:0 0 14px;font-size:1.2rem;font-weight:900}
.menutable .mi{display:flex;justify-content:space-between;border-bottom:1px dotted var(--line);padding:8px 2px}
.term{background:#22312e;border-radius:22px;padding:22px;max-width:320px;margin:auto;color:#fff;text-align:center;box-shadow:var(--shadow)}
.term .amt2{font-size:2rem;font-weight:900;color:#ffb02e}
.term .ok{background:#e7f6ee;color:#0a7d42;font-weight:900;border-radius:999px;padding:6px 18px;display:inline-block;margin-top:12px}
@media(max-width:860px){.shelf,.imggrid{grid-template-columns:repeat(2,1fr)}.slots{grid-template-columns:1fr}.chatbox{position:static;margin-top:14px;max-width:none}}
@media(prefers-reduced-motion:reduce){.bars i,.flowband .track,.wheel,.gacha,.rangerect,.chart i{animation:none}}
@media(max-width:860px){.grid,.grid2,.steps{grid-template-columns:1fr}.nav nav{display:none}section{padding:56px 0}table{font-size:.88rem}th,td{padding:11px 10px}.contact-form{padding:26px 20px}}
"""

JS = r"""
(function(){
  var form=document.getElementById("contactForm"),modal=document.getElementById("contactModal");
  if(!form||!modal)return;
  var closeBtn=document.getElementById("contactClose"),timer=null;
  function open(){modal.hidden=false;modal.classList.add("open");}
  function close(){modal.classList.remove("open");modal.hidden=true;if(timer)clearTimeout(timer);}
  Array.prototype.forEach.call(document.querySelectorAll("[data-contact-open]"),function(b){b.addEventListener("click",open);});
  if(closeBtn)closeBtn.addEventListener("click",close);
  modal.addEventListener("click",function(e){if(e.target===modal)close();});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&modal.classList.contains("open"))close();});
  form.addEventListener("submit",function(e){
    e.preventDefault();
    var status=document.getElementById("contactStatus"),btn=form.querySelector('button[type="submit"]');
    var payload={source:"builder",name:form.elements.name.value.trim(),email:form.elements.email.value.trim(),
      message:form.elements.message.value.trim(),website:form.elements.website?form.elements.website.value:""};
    if(btn)btn.disabled=true;
    if(status)status.textContent="送信しています…";
    fetch("https://dx-taro.web.app/api/v1/public/site-contact",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)})
    .then(function(res){return res.json().catch(function(){return{};}).then(function(data){
      if(!res.ok)throw new Error((data.messages&&data.messages[0])||data.message||"送信に失敗しました。時間をおいてもう一度お試しください。");
      form.reset();
      if(status)status.textContent="送信しました。ありがとうございます。返信はメールでお送りします。";
      timer=setTimeout(close,1800);
    });})
    .catch(function(err){if(status)status.textContent=err.message||"送信に失敗しました。時間をおいてもう一度お試しください。";})
    .then(function(){if(btn)btn.disabled=false;});
  });
})();
"""

GTM = """<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MV2Q72HJ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());</script>"""

def head(title, desc, url):
    return f"""<!doctype html>
<html lang="ja"><head>
{GTM}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="light">
<link rel="icon" type="image/svg+xml" href="/builder/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/builder/favicon-32.png">
<link rel="apple-touch-icon" href="/builder/apple-touch-icon.png">
<title>{html.escape(title)}｜DX-taro じぶんでサイト作成</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}｜DX-taro じぶんでサイト作成">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/builder/features/assets/features.css">
</head><body>
<header class="site"><div class="wrap nav"><a class="logo" href="/builder/">DX-taro <b>じぶんでサイト作成</b></a>
<nav><a href="/builder/">紹介ページ</a><a href="/builder/features/">機能一覧</a><a href="https://dx-taro.com/base/">Base一覧</a><a href="https://dx-taro.com/parts/">部品カタログ</a></nav>
<a class="btn primary" style="min-height:44px;padding:8px 22px" href="https://dx-taro.web.app/signup">申し込む</a></div></header>
"""

FOOT = """
<section class="cta"><div class="wrap">
<h2>思いついたら、話すだけ。</h2>
<p class="lead">あなたのサイトは、あなたの言葉から生まれます。機能は全プラン同じで、違うのは数だけです。</p>
<div class="cta-btns"><a class="btn primary" href="https://dx-taro.web.app/signup">料金を見て申し込む</a>
<button class="btn ghost" type="button" data-contact-open>問い合わせる</button></div>
</div></section>
<div class="contact-modal" id="contactModal" role="dialog" aria-modal="true" aria-labelledby="contactTitle" hidden>
<form class="contact-form" id="contactForm">
<button class="contact-close" type="button" id="contactClose" aria-label="閉じる">×</button>
<h3 id="contactTitle">お問い合わせ</h3>
<p class="contact-lead">分からないこと、相談したいことは、ここからどうぞ。</p>
<label>お名前<input type="text" name="name" required autocomplete="name" placeholder="例：山田 花子"></label>
<label>メールアドレス<input type="email" name="email" required autocomplete="email" placeholder="例：hanako@example.jp"></label>
<label>内容<textarea name="message" required placeholder="お問い合わせの内容を書いてください"></textarea></label>
<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
<button class="btn primary" type="submit">送信する</button>
<p class="contact-note" id="contactStatus" role="status"></p>
</form></div>
<footer><div class="wrap">
<div>DX-taro じぶんでサイト作成<br>運営：Everyone's合同会社</div>
<div><a href="/builder/">紹介ページ</a> ／ <a href="/builder/features/">機能一覧</a> ／ <a href="https://dx-taro.com/base/">Base一覧</a> ／ <a href="https://dx-taro.com/parts/">見せ方部品カタログ</a><br>
<a href="/builder/privacy/">プライバシーポリシー</a> ／ <a href="/builder/terms/">利用規約</a> ／ <a href="/builder/tokushoho/">特定商取引法に基づく表記</a> ／ <a href="/builder/security/">セキュリティ</a></div>
</div></footer>
<script src="/builder/features/assets/features.js"></script>
</body></html>
"""

CHAPTERS = [
    ("make", "01 ／ サイトを作る", "編集画面はありません。話して、見て、公開する。",
     "完成見本（Base）を選ぶか、作りたいイメージをAIに伝えるだけ。あとはプレビューを見ながら話せば、移動も変更も追加も、全部ことばで終わります。"),
    ("media", "02 ／ 素材の管理", "写真も動画もPDFも、番号でAIに言える。",
     "素材はサイトごとにフォルダで管理し、A-1のように番号が付きます。「A-1の写真を使って」と、そのままAIに指定できます。"),
    ("shop", "03 ／ お店の機能", "サイトに、お店の機能も付いてきます。",
     "美容室・飲食店など、予約が商売の中心の店向けの機能まで、全てのプランに標準装備です。業種タイプを選ぶと、業務に合った機能だけが表示されます。"),
    ("types", "04 ／ 業種タイプ", "業種を選ぶと、要らない機能は出てきません。",
     "予約・メニュー・会計の形は、どの業種もよく似ています。だから、業種ごとに要らないものを削る形にしました。"),
    ("pay", "05 ／ カード決済", "会計に、カード決済を付けられます。",
     "登録したら、その日からカード決済が使えるようになります。お金はお店自身の口座に直接入ります。"),
    ("plan", "06 ／ 料金との関係", "機能は全プラン同じ。違うのは数だけ。",
     "ここで説明した機能は、どのプランでも全部使えます。プランで変わるのは、作れるサイト数・ページ数・試作の数だけです。"),
]
CH = {c[0]: c for c in CHAPTERS}

# slug, chapter, icon, title, lead, points[(h,p)], steps[(h,p)], say[], note, related[], extra_html
F = []
def feat(*a): F.append(a)

feat("agnostic-ai","make","AI","AGNOSTIC AI（AI連携）",
 "このシステム自体はAIを呼びません。お使いの対応AIをつないで、そのまま使う設計です。AIが変わっても、作り方は変わりません。",
 [("つないだAIが、そのまま作り手に","コンソールでAI連携をONにしてキーを発行し、お使いのAIに渡すだけ。あとはAIと話すと、サイトが出来ていきます。"),
  ("使い方も、その場で聞ける","説明書はAI側が読み込むので、「どうやって公開するの？」と聞けば、その場で答えてくれます。マニュアルを探す必要がありません。"),
  ("AIの料金","AIの利用料は、お使いのAIサービスの料金がそのままかかります。このシステムがAI利用料を請求することはありません。その分、月額自体を抑えてあります。無料枠の多いAIをご利用すれば、ほぼAI料金のご負担なくご利用いただけます。"),
  ("情報の扱いも正直に","AIが読んだ情報は、そのAIの会社へ渡ります。だからこそ、お客さんの連絡先などはAIに渡らない形（マスキング）で守れる設計にしています。")],
 [("AI連携をONにする","コンソールのAI連携画面でONにして、キーを発行します。"),
  ("AIにキーを渡す","お使いの対応AIに、キーと説明書の場所を伝えます。<br>接続一式をコピーボタンでコピーして、お使いのAIに渡します。"),
  ("話して作る","「美容室のサイトを作りたい」と話しかけるだけ。あとはプレビューを見ながら話します。")],
 ["美容室のサイトを作りたい","このサイト、もっと明るくして","予約ボタンを右上に大きく"],
 "対応AIの種類は順次増やしています。つなぎ方が分からないときは、問い合わせからどうぞ。",
 ["base-library","preview","parts"],"")

feat("base-library","make","書","Base書庫（完成見本）",
 "業種ごとの完成見本が33件並んだ書庫です。ゼロから考えるのではなく、プロの完成形を開いて、自分の店の形に手直ししていくから速いのです。",
 [("サクッと開ける","書庫の一覧から、気になる見本をそのまま開けます。普通はPCのフォルダーを開いてファイルを探さないと見られませんが、ここでは一覧からすぐ開いて、すぐ比べられます。実際にサイトを作っている人が欲しい形です。"),
  ("自分のシステム内は、全部出る","契約後は、書庫の中の見本が全部開けます。美容室、カフェ、会社、マルシェ、八百屋、カレー屋まで。業種が違っても、構成や見せ方の参考になります。"),
  ("完成形から手直しする","見本は「完成品」です。店名、写真、メニューを自分のものに替えていく形なので、白紙から組み立てるよりずっと速く、形も崩れません。"),
  ("気に入った見本で、すぐ始める","「このサイトで作り始める」を押せば、その見本を土台に自分のサイト作りが始まります。あとはAIと話して手直しするだけです。")],
 [("書庫を開く","コンソールのBase一覧から、業種ごとの完成見本を眺めます。"),
  ("開いて比べる","気になる見本をサクッと開いて、構成や雰囲気を比べます。"),
  ("このサイトで作り始める","決めた見本を土台に、AIと話して自分の店の形にしていきます。")],
 ["この見本みたいな雰囲気で作りたい","Baseのカフェのやつを土台にして","見本のこの部分だけ取り入れて"],
 "公開ページのBase一覧では、上から6件がそのまま開けます。その下は契約後に開けます。",
 ["trial-my-library","parts","preview"],"")

feat("parts","make","部","部品カタログ",
 "見せ方の部品が30件、番号と名前付きで並んでいます。AIはカタログから選んで組むので形が崩れず、気になった部品は番号で指定できます。",
 [("番号で指定できる","「P-03を入れて」と番号で言えます。横スライドカード、流れる画像帯、ビフォーアフター、FAQ、クーポンなど、見せ方の部品が揃っています。"),
  ("自由に描かせないから、崩れない","AIが勝手に自由な形を作るのではなく、カタログの部品から選んで組みます。だから、どのサイトもきれいに仕上がります。"),
  ("幅・角度・速さは言葉で","部品の幅、大きさ、速さ、角度などはAIに言うと変えられます。横に流れる画像帯は「角度つけて」と言うと斜めにもなります。"),
  ("動きも見て選べる","部品カタログでは、実際の動きを見ながら選べます。マウスを当てると大きくなるカードなど、動きのある部品も揃っています。")],
 [("カタログを見る","部品カタログで、番号と名前、動きを確認します。"),
  ("番号で頼む","AIに「P-21を入れて。スタッフ紹介に使いたい」と伝えます。"),
  ("言葉で調整する","「もっと大きく」「角度つけて斜めに流して」と、言葉で調整します。")],
 ["P-03を入れて","横スライドカードを付けて。マウスを当てると大きくなるように","流れる画像帯を角度つけて斜めに"],
 "部品カタログは公開ページでも見られます：https://dx-taro.com/parts/",
 ["base-library","agnostic-ai","preview"],"")

feat("preview","make","◎","全画面プレビュー",
 "作業画面はプレビューが主役です。公開時そのままの姿を全画面で見ながら、浮かせたチャットで話せます。小さなサムネイル越しではありません。",
 [("公開時そのままの姿","プレビューは、公開したときとまったく同じ姿です。「公開したら崩れた」がありません。"),
  ("見ながら話す","プレビューに浮かせたチャットでAIと話します。直したい場所を見ながら、その場で頼めます。"),
  ("共有プレビュー","プレビューの状態はAIと共有されています。今見ている色、端末、範囲選択をAIが読めるので、「この感じで」が通じます。"),
  ("スマホでも同じ","スマホで話しながら「ここ、ここ」と指す使い方もできます。お客様が見る画面と、あなたが作る画面が同じです。")],
 [("サイトを開く","コンソールのサイト一覧から「開く」を押すと、プレビューが全画面で出ます。"),
  ("見ながら話す","気になる場所を見ながら、AIに言葉で伝えます。"),
  ("そのまま公開","出来上がったら、公開ボタンひとつで公開できます。")],
 ["この見出し、もっと大きく","写真を明るくして","予約ボタンを右上に"],
 "",
 ["range-select","color-palette","device-preview"],"")

feat("range-select","make","▣","範囲選択",
 "気になる場所は、プレビュー上をドラッグして範囲選択。選んだ範囲がAIにそのまま共有されるので、「この辺の、この部分」という曖昧な言い回しが要らなくなります。",
 [("場所を指して伝えられる","言葉で場所を説明しなくても、ドラッグで囲めば伝わります。色や場所を言葉でうまく伝えられるか不安な方でも大丈夫です。"),
  ("自由な四角で囲める","範囲は自由な長方形で選べます。見出しだけ、写真だけ、ボタンだけ、と狙って指定できます。"),
  ("空クリックで解除","何もない所を押せば選択解除できます。間違えて囲んでも、すぐやり直せます。"),
  ("プレビューは指定専用","範囲選択は場所をAIに共有する道具で、プレビュー自体でサイトを変更することはありません。変更はAIとの会話で行います。")],
 [("プレビューを開く","直したいサイトのプレビューを全画面で開きます。"),
  ("ドラッグで囲む","気になる場所をドラッグして範囲選択します。"),
  ("AIに伝える","「ここを明るくして」と言えば、囲んだ場所のことだとAIに伝わります。")],
 ["ここを明るくして","この部分、要らない","ここに写真を入れて"],
 "",
 ["preview","color-palette","agnostic-ai"],"")

feat("color-palette","make","◐","カラーパレット",
 "丸いカラーパレットは、画面外まで自由に動かせます。テーマカラーを変えると、本文の背景・見出し・ボタンが一斉に変わります。色は試し表示だけで、保存されません。",
 [("試し表示だけ、保存されない","色を変えても保存はされません。気軽に試して、「この感じで」とAIに伝えられます。試した色はAIも読めます。"),
  ("全体がテーマに合って変わる","テーマカラーで変わるのはヒーロー画像ではなく、本文側の背景やボタンなどです。全体の色がテーマに合って一斉に変わります。"),
  ("画面外まで自由に動かせる","パレットは画面の外まで自由に動かせます。プレビューの邪魔にならない場所に置いて、話しながら色を試せます。"),
  ("言葉でも指定できる","「落ち着いた和の感じに」と言葉で頼むこともできます。パレットで試すのと、言葉で頼むのと、両方使えます。")],
 [("パレットを開く","プレビューのカラーパレットを開きます。"),
  ("色を試す","色を変えると、本文の背景・見出し・ボタンがその場で変わります。"),
  ("AIに伝える","「この感じで」と言えば、試した色をAIが読み取って反映します。")],
 ["この感じで","全体の色を深緑に寄せて","もっと明るい雰囲気に"],
 "試し表示の色は保存されません。反映したいときは、AIに伝えてください。",
 ["preview","range-select","device-preview"],"")

feat("device-preview","make","▭","端末プレビュー切替",
 "パソコン／タブレット／スマホ表示を即座に切り替えられます。タブレットは横長が基本で、スマホとタブレットは縦向き・横向きも切り替えられます。",
 [("実寸感の枠で見る","端末の枠は実寸感の縦横比で表示され、中だけがスクロールします。実際にその端末で見た姿に近い形で確認できます。"),
  ("縦向き・横向きも切り替え","スマホとタブレットは、縦向き／横向きボタンで切り替えられます。タブレットは横長が既定、スマホは縦向きが既定で、端末ごとに向きを覚えます。"),
  ("AIと同じものを見る","今どの端末・どの向きで見ているかはAIも読めます。「スマホで見ると崩れてる」と言えば、同じ姿を見て直してくれます。"),
  ("スマホで話しながら指す","スマホで話しながら「ここ、ここ」と指して、ボタンの色を試す使い方もできます。")],
 [("端末を選ぶ","プレビュー上部のPC／タブレット／スマホボタンで切り替えます。"),
  ("向きを切り替える","スマホ・タブレットでは縦向き／横向きボタンで向きを変えられます。"),
  ("AIに伝える","気になる崩れがあれば、そのままAIに伝えます。")],
 ["スマホで見ると文字が小さい","タブレット横長で見て、ここを直して"],
 "",
 ["preview","range-select","color-palette"],"")

feat("publish-history","make","↺","公開とバージョン履歴",
 "公開はボタンひとつ。公開のたびに履歴が残るので、いつでも前の状態に戻せます。思い切って試せます。",
 [("公開はボタンひとつ","出来上がったら、公開ボタンを押すだけです。難しい手続きはありません。"),
  ("履歴が残る","公開のたびに、そのときの状態が履歴として残ります。"),
  ("いつでも戻せる","間違えて大きく変えてしまっても、前の状態に戻せます。思い切って試せるのは、このためです。"),
  ("下書きと公開は別","編集中の内容は下書きで、公開中のページとは別です。公開ボタンを押すまで、お客様が見るページは変わりません。")],
 [("プレビューで確認","公開時そのままの姿を全画面プレビューで確認します。"),
  ("公開ボタンを押す","ボタンひとつで公開されます。"),
  ("戻したくなったら","バージョン履歴から、前の状態に戻せます。")],
 ["公開して","昨日の状態に戻して"],
 "公開は、あなたがボタンを押したときだけ行われます。AIが勝手に公開することはありません。",
 ["preview","trial-my-library","custom-domain"],"")

feat("trial-my-library","make","書","試作枠とMY書庫",
 "公開できない試作枠で、別の案を気軽に試せます。作ったサイトやページはMY書庫にしまっておけて、プランの上限を超えても残せます。書庫はサクッと開けるのが強みです。",
 [("試作は、本番とは別枠","試作枠は公開用サイト数とは別にあります。ライトプランでも本番1サイト＋試作1個。1サイト契約でも、試作が作れます。試作は「あなたのサイト」一覧に並んで出るので、空きがひと目で分かります。"),
  ("気に入ったら昇格、戻すのも自由","試作が気に入ったら公開用に昇格できます。逆に、本番を試作に戻すこともできます。案を比べながら進められます。"),
  ("MY書庫は、しまっておける場所","作ったサイトやページはMY書庫に入れておけます。プランの上限を超えても残せるので、過去の案や、季節もののページを消さずに取っておけます。"),
  ("サクッと開ける","書庫に入れたものは、一覧からサクッと開けます。普通はPCのフォルダーを開いて探さないと見られませんが、ここではその場で開いて比べられます。実際にサイトを作っている人が欲しい機能です。")],
 [("試作を作る","サイト一覧の試作枠から「試作を作る」を押します。本番とは別に作れます。"),
  ("比べる","本番と試作を並べて開き、見比べます。"),
  ("昇格・書庫へ","気に入ったら公開用に昇格。残しておきたいものはMY書庫へ入れます。")],
 ["別の案も試作で作って","この試作を本番にして","去年のページ、書庫から出して"],
 "試作枠の数はプランで変わります（ライト1・スタンダード1・プロ3・プロマックス5）。MY書庫のアーカイブは上限なく残せます。",
 ["base-library","publish-history","pricing"],"")

feat("custom-domain","make","名","独自ドメイン特典",
 "独自ドメインはアカウントに1つ、特典として付けられます。あなたの店の名前で公開できます。",
 [("アカウントに1つ、特典","独自ドメインは、アカウントごとに1つ特典として付けられます。プランによらず同じです。"),
  ("店の名前で公開できる","公開URLが、あなたの店の名前になります。名刺やチラシにも載せられます。"),
  ("申し込み時に受け付け","独自ドメインの希望は、お申し込みのときに受け付けます。")],
 [("申し込み時に伝える","お申し込みのときに、希望のドメインを伝えます。"),
  ("公開する","サイトが出来上がったら、独自ドメインで公開できます。")],
 ["独自ドメインで公開したい"],
 "独自ドメイン特典はアカウントに1つです。2つ目以降の扱いは、問い合わせからご相談ください。",
 ["publish-history","pricing","agnostic-ai"],"")

feat("images","media","画","画像管理・編集",
 "画像は1サイト50枚まで。フォルダと番号で管理し、「A-1の写真を使って」とAIにそのまま指定できます。編集もその場でできます。",
 [("フォルダと番号で管理","画像はフォルダ（A、B、C…）と番号（A-1、A-2…）で管理します。番号でAIに指定できるので、「あの写真」が一発で伝わります。"),
  ("その場で編集","切り抜き・回転・反転・明るさ・コントラスト・色味をその場で調整できます。範囲を選んで「ここ」とAIに指定もできます。"),
  ("枝番号で前の状態も残る","編集して上書きしても、枝番号（A-5-1のように）で前の状態が残ります。戻したくなっても大丈夫です。"),
  ("店舗側にも別々に設置","画像フォルダは店舗設定側にも別々にあります。商品写真とサイト用の素材が混ざりません。")],
 [("アップロードする","画像をアップロードすると、フォルダと番号が付きます。"),
  ("編集する","切り抜きや明るさの調整をその場で行います。"),
  ("番号で頼む","AIに「A-1の写真をトップに使って」と伝えます。")],
 ["A-1の写真をトップに使って","この写真、明るくして","商品写真を一覧に入れて"],
 "画像は1サイト50枚までです。",
 ["videos","pdf","parts"],"")

feat("videos","media","動","動画管理",
 "動画は1サイト10本まで。動画もフォルダと番号で管理し、どの動画をどこに使うかAIにそのまま指定できます。",
 [("フォルダと番号で管理","動画も画像と同じく、フォルダと番号（枝番号含む）で管理します。"),
  ("AIにそのまま指定","「この動画をトップで流して」と、番号で指定できます。"),
  ("店舗側にも別々に設置","動画フォルダも店舗設定側に別々にあります。サイト用と店舗用が混ざりません。")],
 [("アップロードする","動画をアップロードすると、フォルダと番号が付きます。"),
  ("番号で頼む","AIに、どの動画をどこに使うか伝えます。")],
 ["この動画をトップで流して","動画を小さく表示して"],
 "動画は1サイト10本まで（1本20MBまで）です。",
 ["images","pdf","preview"],"")

feat("pdf","media","文","PDF管理",
 "メニュー表や資料のPDFを、サイトごとにフォルダで管理。そのままサイトに載せられます。",
 [("フォルダで管理","PDFもサイトごとにフォルダで管理し、番号が付きます。"),
  ("そのまま載せられる","メニュー表や資料のPDFを、そのままサイトに載せられます。"),
  ("店舗側にも別々に設置","PDFフォルダも店舗設定側に別々にあります。")],
 [("アップロードする","PDFをアップロードします。"),
  ("載せる場所を頼む","AIに、どのページに載せるか伝えます。")],
 ["このPDFをメニューページに載せて"],
 "",
 ["images","menu-sheet","videos"],"")

def scr(title, sub, rows):
    r = "".join(f'<div class="row"><span>{a}</span><span class="{c}">{b}</span></div>' for a,b,c in rows)
    return f'<div class="scr"><div class="scr-bar"><span>{title}</span><small>{sub}</small></div><div class="scr-in">{r}</div></div><p class="note">画面は架空のお店のデモです。</p>'

feat("reservation","shop","予","予約・予約管理",
 "お客さんはサイトからそのまま予約できます。管理画面ではカレンダーと一覧でまとめて見られ、印刷もできます。",
 [("サイトからそのまま予約","予約ページはサイトの中にあります。外部の予約サイトへ飛ばす必要がありません。"),
  ("カレンダーで一目","管理画面は左にカレンダー、右に一覧。件数のバッジで、その日の混み具合がひと目で分かります。"),
  ("期間を選んで印刷","1日分でも、期間をドラッグで選んでまとめてでも、そのまま印刷できます。残りの席数も分かります。")],
 [("業種タイプを選ぶ","予約を使う業種タイプを選ぶと、予約機能が表示されます。"),
  ("受付を設定する","受付時間や席数などを設定します。AIに頼んで設定することもできます。"),
  ("管理画面で見る","入った予約は管理画面のカレンダーと一覧で確認します。")],
 ["予約の受付時間を17時からにして","今週の予約を教えて"],
 "",
 ["nomination","pos","industry-types"],
 scr("予約管理","カレンダーで一目",[("<b>17:00</b>　田中様　2名","確定","badge"),("<b>18:30</b>　鈴木様　4名","確定","badge"),("<b>19:30</b>　佐藤様　6名","確定","badge")]))

feat("pos","shop","レ","POSレジ",
 "タブレットがそのままレジに。席ごとの注文と会計、預かり金額とお釣り、領収書・レシートまで。画面の色と配置はAIで自在にカスタマイズできます。",
 [("席ごとの注文と会計","席ごとに注文と未会計合計が並びます。モバイルオーダーやスタッフ注文も、ここに集まります。"),
  ("お釣りも領収書も","預かり金額を入れるとお釣りが出ます。領収書・レシートもその場で出せます。"),
  ("画面はAIでカスタマイズ","色と配置はAIに頼んで自在に変えられます。お店の雰囲気に合わせられます。"),
  ("問い合わせもここに","サイトの問い合わせはPOS画面の受信箱に入り、未読のお知らせも出ます。")],
 [("商品を登録する","メニューや商品を登録します。写真も付けられます。"),
  ("席を選んで会計","注文が入った席を選んで、現金かカードで会計します。"),
  ("領収書を出す","必要なら、その場で領収書・レシートを出します。")],
 ["レジ画面の色をお店に合わせて","今日の売上を教えて"],
 "レシートプリンターはお店側でご用意ください（ブラウザ印刷に対応）。",
 ["mobile-order","staff-order","card-payment"],
 scr("POSレジ","本日の売上 ¥24,800",[("<b>カウンター1</b>　刺身盛り合わせ ×1、焼き餃子 ×2","¥2,540","amt"),("<b>ボックス1</b>　海老の天ぷら ×2、握り盛り合わせ ×1","¥2,840","amt"),("<b>座敷</b>　宴会コース ×1、ドリンク ×6","¥6,200","amt")]))

feat("mobile-order","shop","注","モバイルオーダー",
 "席のQRコードを読み取るだけで、お客さんのスマホから注文できます。アプリのインストールは要りません。",
 [("QRを読むだけ","席のQRコードをお客さんのスマホで読むと、注文画面が開きます。アプリは要りません。"),
  ("注文はそのままレジへ","注文はPOSレジに届きます。注文履歴と現在の合計も、お客さんの画面で見られます。"),
  ("色やスタイルも選べる","注文画面の色やスタイルも選べ、更なるカスタマイズもAIに頼めます。"),
  ("ガチャやクーポンも","注文をきっかけに、ガチャやクーポンを付けることもできます。")],
 [("商品を登録する","メニューと写真、価格を登録します。"),
  ("QRカードを置く","席ごとにQRカードを印刷して置きます。"),
  ("注文を受ける","お客さんの注文がPOSレジに届きます。")],
 ["モバイルオーダーの色を変えて","人気メニューを上に並べて"],
 "",
 ["pos","staff-order","gacha-coupon"],
 scr("モバイルオーダー","カウンター1",[("旬魚の刺身盛り合わせ","¥1,580","amt"),("焼き餃子","¥480","amt"),("<b>合計</b>","¥2,540","amt")]))

feat("staff-order","shop","員","スタッフ注文",
 "店員さんが席を選んで注文を入れる画面です。口頭で受けた注文も、ここから入れられます。",
 [("席を選んで注文","席の一覧から選んで、注文を入れます。席ごとの未会計合計と履歴が見られます。"),
  ("POSには「店員」と表示","スタッフ注文はPOS側に「店員」からの注文として表示されるので、お客さんの注文と区別できます。"),
  ("1つのQRを複数端末で","スタッフ用のQRは1つで、複数の端末から使えます。")],
 [("スタッフ用QRを開く","店員さんの端末でスタッフ注文画面を開きます。"),
  ("席を選ぶ","注文を受けた席を選びます。"),
  ("注文を入れる","商品を選んで注文を入れると、POSに届きます。")],
 ["スタッフ注文の画面をシンプルにして"],
 "",
 ["pos","mobile-order","qr-print"],
 scr("店員用オーダー","席を選んで注文",[("<b>カウンター2</b>　未会計","¥1,330","amt"),("<b>カウンター3</b>　未会計","¥980","amt"),("1つのQRを、複数の端末で使えます","店員","badge")]))

feat("nomination","shop","指","指名予約",
 "美容室・理容室、ネイル、マツエク向け。担当スタッフを登録すると、お客さんが予約のときに指名できます。",
 [("担当を登録する","担当スタッフを登録すると、予約フォームに指名の選択が出ます。"),
  ("担当1人1枠1組","同じ時間に同じ担当へ予約が重なることはありません。埋まっている担当は選べなくなります。"),
  ("指名なしは自動割当","指名なしの予約は、空いている担当に自動で割り当てられます。"),
  ("管理画面にも担当名","予約管理・印刷・AIへの一覧にも担当名が出ます。")],
 [("業種タイプを選ぶ","「予約会計型・指名あり」を選びます。"),
  ("担当を登録する","担当スタッフを登録します。AIに頼んで登録することもできます。"),
  ("予約を受ける","お客さんが指名して予約できます。")],
 ["担当スタッフを3人登録して","今日の指名予約を教えて"],
 "",
 ["reservation","industry-types","pos"],"")

feat("menu-sheet","shop","品","メニュー表作成",
 "登録した商品と写真を使い、カテゴリごとに並んだメニュー表をAIで自在にデザイン作成。そのまま印刷・PDFで出せます。",
 [("登録済みの商品と写真で","POSやモバイルオーダー用に登録した商品と写真を、そのまま使います。二重登録は要りません。"),
  ("デザインはAIで自在","カテゴリごとに並んだメニュー表を、AIでデザイン作成できます。お店の雰囲気に合わせられます。"),
  ("印刷・PDFで出せる","出来上がったメニュー表は、そのまま印刷・PDFで出せます。値段を変えたら、その場で作り直せます。")],
 [("商品を登録する","商品と写真、価格を登録します。"),
  ("AIにデザインを頼む","「メニュー表を作って」と頼むと、カテゴリごとに並んだ形で作ります。"),
  ("印刷する","そのまま印刷・PDFで出します。")],
 ["メニュー表を作って。和の感じで","値段を変えたのでメニュー表を作り直して"],
 "",
 ["pos","mobile-order","pdf"],"")

feat("gacha-coupon","shop","当","当たり・ガチャ・クーポン",
 "来店や注文をきっかけに、当たり・ガチャ・クーポンを付けられます。リピートの仕掛けを、サイトの中に作れます。",
 [("きっかけを選べる","来店や注文をきっかけに、当たり・ガチャ・クーポンを出せます。"),
  ("有効期間も設定できる","クーポンの有効期間を設定して、次回来店につなげられます。"),
  ("使い方はAIに聞ける","「このガチャ、どう使うの？」とAIに聞けば、お店に合った具体的な案を出してくれます。")],
 [("機能をONにする","当たり・ガチャ・クーポンのどれを使うか選びます。"),
  ("条件を設定する","きっかけや有効期間を設定します。"),
  ("AIに案を聞く","使い方に迷ったら、AIに具体案を出してもらいます。")],
 ["このガチャ、どう使うの？","来店クーポンを付けて"],
 "",
 ["mobile-order","pos","reservation"],"")

feat("contact-form","shop","便","問い合わせフォーム＋受信箱",
 "サイトに問い合わせフォームを付けられます。届いた問い合わせはPOS画面の受信箱で見られ、未読のお知らせも出ます。",
 [("その場で送信できる","フォームはその場で送信されます。お客さんのメールアプリが立ち上がることはありません。"),
  ("受信箱とお知らせ","届いた問い合わせはPOS画面の受信箱に入り、未読バッジやお知らせが出ます。受信先メールアドレスにも届きます。"),
  ("連絡先はAIに渡らない","お客さんの連絡先は、AIには渡らない形で守られます。AIが読めるのは名前と件名だけです。")],
 [("フォームを付ける","サイトに問い合わせフォームを付けます。AIに頼んで付けることもできます。"),
  ("受信先を設定する","設定で受信先メールアドレスを入れます（空欄ならログイン中のアドレスへ届きます）。"),
  ("受信箱で見る","届いた問い合わせをPOS画面の受信箱で確認します。")],
 ["問い合わせフォームを付けて","問い合わせが来たら教えて"],
 "",
 ["pos","agnostic-ai","reservation"],"")

feat("analytics","shop","析","売上集計とAI分析",
 "売上・人気メニュー・時間帯の動きは集計されていきます。AIにつないで聞けば、欲しいデータを読み取って集計・分析できます。",
 [("集計は自動で","売上・人気メニュー・時間帯の動きが、日々集計されていきます。"),
  ("AIに聞けば分析できる","「今週の売上を分析して」と聞けば、今日・今週・今月の様子など、欲しいデータを読み取って集計・分析できます。"),
  ("分析画面は準備中","分析を見返す専用画面は準備中です。集計と、AIに聞く分析は今すぐ使えます。")],
 [("お店の機能を使う","予約・注文・会計のデータが集まります。"),
  ("AIに聞く","「今月の人気メニューは？」と聞くだけです。")],
 ["今週の売上を分析して","人気メニューを教えて","時間帯ごとの動きを見せて"],
 "分析を見返す専用画面は準備中です。",
 ["pos","reservation","agnostic-ai"],"")

feat("qr-print","shop","QR","QRカード・商品一覧の印刷",
 "席のQRカードはデザインを選んで印刷できます。商品一覧もそのまま印刷できます。",
 [("QRカードのデザインを選べる","席のQRカードは、デザインや文言を選んで印刷できます。お店の雰囲気に合わせられます。"),
  ("商品一覧も印刷できる","登録した商品の一覧を、そのまま印刷できます。棚札や確認用に使えます。")],
 [("デザインを選ぶ","QRカードのデザインと文言を選びます。"),
  ("印刷する","席の数だけ印刷して置きます。")],
 ["QRカードのデザインを変えて"],
 "",
 ["mobile-order","staff-order","menu-sheet"],"")

feat("industry-types","types","業","業種タイプ",
 "業種を選ぶと、要らない機能は出てきません。設定画面も、お客さんが見る受付画面も、タイプに合わせて変わります。",
 [("飲食型","飲食店向け。予約、席、モバイルオーダー、スタッフ注文、POSレジ、売上集計、ガチャ・クーポン。全部入りです。"),
  ("予約会計型・指名なし","整体・鍼灸、動物病院、その他向け。予約、メニュー（施術・サービス）一覧、POS会計、売上集計、クーポン。席やモバイルオーダーは出しません。"),
  ("予約会計型・指名あり","美容室・理容室、ネイル、マツエク向け。予約会計型の機能に、担当スタッフの指名予約が加わります。"),
  ("予約だけ型／サイトだけ型","歯科・クリニック、士業向けは予約だけ。お店の機能が要らない方は、サイトだけ型で店舗機能そのものを出しません。")],
 [("タイプを選ぶ","サイト設定で業種タイプを選びます。"),
  ("要らない機能が消える","設定画面も受付画面も、タイプに合った機能だけになります。")],
 ["うちは美容室だから指名ありにして","予約だけ使いたい"],
 "",
 ["reservation","nomination","pos"],
 """<table>
<tr><th>タイプ</th><th>向いている業種</th><th>使える機能</th></tr>
<tr><td><b>飲食型</b></td><td>飲食店</td><td>予約、席、モバイルオーダー、スタッフ注文、POSレジ、売上集計、ガチャ・クーポン</td></tr>
<tr><td><b>予約会計型・指名なし</b></td><td>整体・鍼灸、動物病院、その他</td><td>予約、メニュー一覧、POS会計、売上集計、クーポン</td></tr>
<tr><td><b>予約会計型・指名あり</b></td><td>美容室・理容室、ネイル、マツエク</td><td>予約会計型＋担当スタッフの指名予約</td></tr>
<tr><td><b>予約だけ型</b></td><td>歯科・クリニック、士業</td><td>予約だけ</td></tr>
<tr><td><b>サイトだけ型</b></td><td>お店の機能が要らない方</td><td>サイト作成だけ</td></tr>
</table>""")

feat("card-payment","pay","決","カード決済",
 "会計にカード決済を付けられます。登録したら、その日から使えるようになります。お金はお店自身の口座に直接入ります。当社が売上を預かることはありません。",
 [("オンラインのカード決済 3.6%","現在のカード決済は、POS会計から決済画面へ進む形です。手数料は成功した決済だけ3.6%で、初期費用も、決済分の月額固定費もかかりません。"),
  ("POS会計でカード決済","POSレジの会計で、現金と並んでカード決済が選べます。連携が有効なときだけ、カード決済ボタンが出ます。"),
  ("タッチ決済端末は対応予定","推奨端末はStripe Reader S700（端末価格46,480円）で、端末はお店でご用意いただく形を予定しています。対面決済の手数料は3.24%です。iD・QUICPay・交通系は使えず、国際ブランドの非接触決済のみ対応予定です。"),
  ("iDなどを使いたい場合","iD・QUICPay・交通系を使いたい場合は、別の決済代行と契約し、別端末を併用してください。その場合、POSと金額は自動連携しません。別端末で決済した後、POSで会計を閉じる手動の形になります。"),
  ("これからは準備中","予約の事前決済、物販、コース契約、月額課金（サブスク）は準備中です。使えるようになったら、このページでお知らせします。")],
 [("登録する","決済事業者の本人確認などの登録を行います。"),
  ("その日から使える","登録したら、その日からカード決済が使えるようになります。"),
  ("会計で選ぶ","POS会計でカード決済を選びます。")],
 ["カード決済を付けたい"],
 "※ 現在のオンラインのカード決済（決済画面へ進む形）の手数料は決済額の3.6%です。タッチ決済端末は対応予定で、推奨端末Stripe Reader S700（端末価格46,480円、端末はお店でご用意いただく形を予定）での対面決済手数料は3.24%です。iD・QUICPay・交通系は使えず、国際ブランドの非接触決済のみ対応予定です。iD・QUICPay・交通系を使いたい場合は、別の決済代行と契約し、別端末を併用してください。その場合、POSと金額は自動連携せず、別端末で決済した後、POSで会計を閉じる手動の形になります。別途、決済事業者の本人確認などの登録が必要になります。端末価格・料率は変わることがあります。",
 ["pos","pricing","reservation"],"")

feat("pricing","plan","料","料金との関係",
 "機能は全プラン同じ。違うのは数だけです。LIGHTプランから思う存分機能を堪能できます。",
 [("全プラン、機能は同じ","サイト作りも、お店の機能も、どのプランでも全部使えます。上のプランでないと使えない機能はありません。"),
  ("違うのは数だけ","プランで変わるのは、作れるサイト数・ページ数・試作の数だけです。"),
  ("初期費用0円・縛りなし","価格はすべて税別、初期費用0円・縛りなしです。AIの利用料は含まれません（お使いのAIサービスの料金が別途かかります）。")],
 [("プランを選ぶ","作りたいサイト数とページ数で選びます。"),
  ("申し込む","申し込み画面からそのまま始められます。")],
 ["どのプランがいい？"],
 "オプション：ページ追加 ＋¥5,000／月（100ページ単位）。検討中の機能として、お客さんごとのカルテ（前回の写真・メモを予約に付ける機能）があります。決まったら、このページでお知らせします。",
 ["trial-my-library","custom-domain","agnostic-ai"],
 """<table class="plan">
<tr><th>プラン</th><th>月額（税別）</th><th>サイト数</th><th>ページ数</th><th>試作枠</th></tr>
<tr><td>ライト</td><td class="price">¥3,800</td><td>1サイト</td><td>30ページまで</td><td>1個</td></tr>
<tr><td>スタンダード</td><td class="price">¥8,800</td><td>3サイト</td><td>120ページまで</td><td>1個</td></tr>
<tr><td>プロ</td><td class="price">¥12,800</td><td>5サイト</td><td>200ページまで</td><td>3個</td></tr>
<tr><td>プロマックス</td><td class="price">¥29,800</td><td>20サイト（2026年内契約なら、ずっと25サイト）</td><td>1,000ページまで</td><td>5個</td></tr>
</table>""")


# ---- 視覚モック（画面の見た目と動きで分かる形） ----
def _browser(url, inner):
    return (f'<div class="browser"><div class="browser-bar"><i></i><i></i><i></i>'
            f'<span class="url">{url}</span></div><div class="mini">{inner}</div></div>')

VISUAL = {
"agnostic-ai": ('<div style="display:flex;gap:26px;align-items:center;justify-content:center;flex-wrap:wrap">'
  '<div class="bars"><i></i><i></i><i></i><i></i></div>'
  '<div style="font-size:2rem;color:var(--teal);font-weight:900">⇄</div>'
  '<div class="chatbox" style="position:static;max-width:340px"><b>あなた</b>「美容室のサイトを作りたい」<br><b>AI</b>「作りました。プレビューを見てください」</div></div>',
  "お使いのAIをつなぐと、話すだけでサイトが出来ていきます"),
"base-library": ('<div class="shelf">'
  + "".join(f'<div class="book"><div class="cov" style="background:{c}">{n}</div><div class="bt">{n}<small>完成見本・そのまま開ける</small></div></div>'
            for n,c in [("美容室","#0f766e"),("カフェ","#b45309"),("八百屋 まる八","#166534"),("お母さんのライスカレー","#c2410c"),
                        ("会社","#155e75"),("マルシェ","#a21caf"),("ネイル","#db2777"),("整体","#0e7490")])
  + '</div>', "完成見本33件が並ぶ書庫。気になる見本をサクッと開いて比べられます"),
"parts": ('<div class="flowband"><div class="track">'
  + "".join(f'<span class="tile" style="background:{c}">{n}</span>' for n,c in
            [("P-21 横スライド","#0f766e"),("P-29 流れる画像帯","#c2410c"),("P-17 ビフォーアフター","#155e75"),
             ("P-19 FAQ","#a21caf"),("P-26 クーポン","#db2777"),("P-30 縦に流れる帯","#166534")]*2)
  + '</div></div>', "見せ方の部品30件。番号で「P-21を入れて」と指定できます"),
"preview": (_browser("preview ― 美容室のサイト",
   '<h4>髪に、やさしい時間を。</h4><p class="sub">完全予約制のプライベートサロン</p><span class="cta">予約する</span>'
   '<div class="chatbox"><b>あなた</b>「写真を明るくして」<br><b>AI</b>「明るくしました」</div>'),
  "公開時そのままの姿を全画面で見ながら、浮かせたチャットで話せます"),
"range-select": ('<div class="rangewrap">' + _browser("preview ― カフェのサイト",
   '<h4>季節のケーキ、はじめました。</h4><p class="sub">いちごのショートケーキ ¥680</p><span class="cta">メニューを見る</span>')
   + '<div class="rangetag">ここ</div><div class="rangerect"></div></div>',
  "ドラッグで囲めば、場所がAIにそのまま伝わります"),
"color-palette": ('<div class="wheel"></div><div class="swatches">'
  + "".join(f'<i style="background:{c}"></i>' for c in ["#0f766e","#166534","#b45309","#c2410c","#db2777","#155e75"])
  + '</div>', "色を試すと、本文の背景・見出し・ボタンが一斉に変わります（試し表示だけ）"),
"device-preview": ('<div class="devices">'
  '<div><div class="dev dev-pc"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">PC</div></div>'
  '<div><div class="dev dev-tab"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">タブレット（横長）</div></div>'
  '<div><div class="dev dev-phone"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">スマホ</div></div></div>',
  "PC／タブレット／スマホ、縦向き・横向きも切り替えて見られます"),
"publish-history": ('<div class="timeline">'
  '<div class="tl"><small>先週</small><b>最初の公開</b></div>'
  '<div class="tl"><small>昨日</small><b>メニュー更新</b></div>'
  '<div class="tl"><small>今日</small><b>写真を差し替え</b> <span class="now">公開中</span></div></div>',
  "公開のたびに履歴が残るので、いつでも前の状態に戻せます"),
"trial-my-library": ('<div class="slots">'
  '<div class="slot"><span class="bdg">公開中</span><b>カフェ みなも</b><p>本番のサイト</p></div>'
  '<div class="slot trial"><span class="bdg">試作（公開できません）</span><b>新しい案</b><p>本番とは別枠で試せます</p></div>'
  '<div class="slot"><span class="bdg" style="background:var(--tint);color:var(--deep)">MY書庫</span><b>去年のページ</b><p>上限を超えても残せます。サクッと開けます</p></div></div>',
  "試作は本番とは別枠。MY書庫にしまえば、上限を超えても残せます"),
"custom-domain": (_browser("your-shop.jp",
   '<h4>あなたの店の名前で、公開。</h4><p class="sub">名刺やチラシにも、そのまま載せられます</p><span class="cta">予約する</span>'),
  "独自ドメインはアカウントに1つ、特典として付けられます"),
"images": ('<div class="imggrid">'
  + "".join(f'<div class="im" style="background:{c}">{n}</div>' for n,c in
            [("A-1 店内","#0f766e"),("A-2 外観","#166534"),("A-3 メニュー","#b45309"),("A-5-1 編集後","#c2410c"),
             ("B-1 スタッフ","#155e75"),("B-2 施術","#db2777"),("C-1 商品","#a21caf"),("C-2 季節","#0e7490")])
  + '</div>', "フォルダと番号で管理。「A-1の写真を使って」とAIに言えます"),
"videos": ('<div class="browser"><div class="mini" style="background:linear-gradient(135deg,#134e4a,#0f766e);color:#fff;text-align:center;padding:44px 22px">'
  '<div class="play">▶</div><h4 style="margin-top:16px;color:#fff">店内の様子（動画）</h4><p class="sub" style="color:#ccfbf1">A-1 ／ フォルダと番号で管理</p></div></div>',
  "動画もフォルダと番号で管理し、AIにそのまま指定できます"),
"pdf": ('<div class="doc"><b>メニュー表.pdf</b><div class="ln m"></div><div class="ln"></div><div class="ln s"></div><div class="ln"></div><div class="ln m"></div></div>',
  "メニュー表や資料のPDFを、そのままサイトに載せられます"),
"nomination": ('<div class="scr"><div class="scr-bar"><span>予約フォーム</span><small>担当を選べます</small></div><div class="scr-in">'
  '<div class="row"><span><b>担当：佐藤</b>　10:00〜</span><span class="badge">指名できます</span></div>'
  '<div class="row"><span><b>担当：鈴木</b>　10:00〜</span><span class="amt">埋まっています</span></div>'
  '<div class="row"><span><b>指名なし</b></span><span class="badge">自動で割り当て</span></div></div></div>',
  "担当1人1枠1組。指名なしは空いている担当に自動で割り当てられます"),
"menu-sheet": ('<div class="menutable"><h4>お品書き</h4>'
  '<div class="mi"><span>旬魚の刺身盛り合わせ</span><b>¥1,580</b></div>'
  '<div class="mi"><span>焼き餃子</span><b>¥480</b></div>'
  '<div class="mi"><span>〆の豚骨らぁ麺</span><b>¥980</b></div>'
  '<div class="mi"><span>半チャーハン</span><b>¥520</b></div></div>',
  "登録した商品と写真で、メニュー表をデザイン作成。そのまま印刷・PDFへ"),
"gacha-coupon": ('<div class="gacha">🎁</div><p class="vis-cap" style="margin-top:20px">当たり！ 次回使えるクーポンをプレゼント</p>',
  "来店や注文をきっかけに、ガチャやクーポンを付けられます"),
"contact-form": ('<div class="scr inbox"><div class="scr-bar"><span>受信箱</span><small>未読 1件</small></div><div class="scr-in">'
  '<div class="row unread"><span><b>山田様</b>　予約について質問です</span><span class="badge">未読</span></div>'
  '<div class="row"><span><b>佐藤様</b>　営業時間を教えてください</span><span>既読</span></div></div></div>',
  "問い合わせはPOS画面の受信箱へ。未読のお知らせも出ます"),
"analytics": ('<div class="chart">'
  + "".join(f'<i class="{"hot" if h==92 else ""}" style="height:{h}%"></i>' for h in [38,45,52,48,66,92,74])
  + '</div><p class="vis-cap">今週の売上（日別）／ AIに聞けば分析もできます</p>',
  "売上・人気メニュー・時間帯の動きが集計されていきます"),
"qr-print": ('<div class="qrcard"><b>カウンター1</b><div class="qr"></div><p style="color:var(--ink2);font-size:.92rem">スマホで読んで、そのまま注文</p></div>',
  "席のQRカードはデザインを選んで印刷できます"),
"card-payment": ('<div class="term"><div>お会計</div><div class="amt2">¥2,540</div><div>カード決済</div><span class="ok">決済完了</span></div>',
  "現在のオンラインのカード決済は、決済画面へ進む形で手数料3.6%です。タッチ決済端末は対応予定です"),
}

BY_SLUG = {f[0]: f for f in F}

def card(f):
    slug, ch, icon, title, lead = f[0], f[1], f[2], f[3], f[4]
    return (f'<a class="card" href="/builder/features/{slug}/"><div class="ic">{icon}</div>'
            f'<h3>{title}</h3><p>{lead}</p><div class="more">詳しく見る →</div></a>')

def render_index():
    out = [head("機能一覧", "じぶんでサイト作成の機能一覧。サイト作りも予約・POSレジ・モバイルオーダーも、全プラン標準装備。機能は全部入りで、違うのは数だけです。", BASE + "/")]
    out.append("""<div class="hero center"><div class="wrap">
<div class="eyebrow">FEATURES</div>
<h1>機能は、全部入り。<br><span class="o">LIGHTプランから</span>思う存分。</h1>
<p class="lead">サイトを作る機能も、予約・POSレジ・モバイルオーダーといったお店の機能も、全てのプランに標準装備です。プランで違うのは、サイト数とページ数だけ。ここでは、使える機能をひとつずつ説明します。</p>
<div class="pill-note">全プラン、機能は同じ。違うのは数だけ。</div>
<div class="toc">""")
    for cid, label, _, _ in CHAPTERS:
        out.append(f'<a href="#{cid}">{label.split("／ ")[1]}</a>')
    out.append("</div></div></div>")
    for i, (cid, label, h2, p) in enumerate(CHAPTERS):
        alt = ' class="alt"' if i % 2 else ""
        out.append(f'<section id="{cid}"{alt}><div class="wrap">'
                   f'<div class="sec-head"><div class="eyebrow">{label}</div><h2>{h2}</h2><p>{p}</p></div>'
                   f'<div class="grid">')
        out += [card(f) for f in F if f[1] == cid]
        out.append("</div></div></section>")
    out.append(FOOT)
    return "".join(out)

def render_feature(f, idx):
    slug, ch, icon, title, lead, points, steps, say, note, related, extra = f
    label = CH[ch][1]
    url = f"{BASE}/{slug}/"
    out = [head(title, lead, url)]
    out.append(f"""<div class="hero"><div class="wrap">
<div class="crumbs"><a href="/builder/">紹介ページ</a> ／ <a href="/builder/features/">機能一覧</a> ／ {title}</div>
<div class="eyebrow">{label}</div>
<h1>{title}</h1>
<p class="lead">{lead}</p>
</div></div>""")
    if slug in VISUAL:
        vhtml, vcap = VISUAL[slug]
        out.append(f'<section style="padding:44px 0 0"><div class="wrap"><div class="vis">{vhtml}'
                   f'<p class="vis-cap">{vcap}</p></div></div></section>')
    if extra:
        out.append(f'<section style="padding-bottom:0"><div class="wrap">{extra}</div></section>')
    out.append('<section><div class="wrap"><div class="sec-head"><h2>できること</h2></div><div class="grid">')
    for h, p in points:
        out.append(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>')
    out.append("</div>")
    if note:
        out.append(f'<p class="note">{note}</p>')
    out.append("</div></section>")
    out.append('<section class="alt"><div class="wrap"><div class="sec-head"><h2>使い方</h2></div><div class="steps">')
    for i, (h, p) in enumerate(steps, 1):
        out.append(f'<div class="step"><span class="no">{i}</span><b>{h}</b><p>{p}</p></div>')
    out.append("</div>")
    if say:
        bubbles = "".join(f'<span class="bub">「{s}」</span>' for s in say)
        out.append(f'<div class="say" style="margin-top:26px"><h3>AIへの言い方の例</h3>{bubbles}'
                   f'<p class="note">詳しい仕様は、つないだAIが説明書を読んで案内します。分からないことは、そのままAIに聞いてください。</p></div>')
    out.append("</div></section>")
    if related:
        out.append('<section><div class="wrap"><div class="sec-head"><h2>あわせて見たい機能</h2></div><div class="grid">')
        out += [card(BY_SLUG[s]) for s in related]
        out.append("</div></div></section>")
    prev_f = F[idx-1] if idx > 0 else None
    next_f = F[idx+1] if idx+1 < len(F) else None
    out.append('<section style="padding-top:0"><div class="wrap"><div class="pager">')
    if prev_f:
        out.append(f'<a href="/builder/features/{prev_f[0]}/"><small>前の機能</small>← {prev_f[3]}</a>')
    else:
        out.append("<span></span>")
    if next_f:
        out.append(f'<a href="/builder/features/{next_f[0]}/" style="text-align:right"><small>次の機能</small>{next_f[3]} →</a>')
    out.append("</div></div></section>")
    out.append(FOOT)
    return "".join(out)

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    with open(os.path.join(ROOT, "assets", "features.css"), "w") as fh: fh.write(CSS)
    with open(os.path.join(ROOT, "assets", "features.js"), "w") as fh: fh.write(JS)
    with open(os.path.join(ROOT, "index.html"), "w") as fh: fh.write(render_index())
    for i, f in enumerate(F):
        d = os.path.join(ROOT, f[0]); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w") as fh: fh.write(render_feature(f, i))
    # sitemap: features配下を入れ直す
    sm_path = os.path.join(ROOT, "..", "..", "sitemap.xml")
    with open(sm_path) as fh: sm = fh.read()
    lines = [l for l in sm.splitlines() if "/builder/features/" not in l]
    urls = [BASE + "/"] + [f"{BASE}/{f[0]}/" for f in F]
    ins = [f"<url><loc>{u}</loc></url>" for u in urls]
    pos = next(i for i, l in enumerate(lines) if "https://dx-taro.com/builder/</loc>" in l)
    lines[pos+1:pos+1] = ins
    with open(sm_path, "w") as fh: fh.write("\n".join(lines) + "\n")
    print(f"features: index + {len(F)} pages, sitemap +{len(urls)}")

if __name__ == "__main__":
    main()
