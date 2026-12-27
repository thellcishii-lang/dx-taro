#!/usr/bin/env python3
# じぶんでサイト作成 機能ページ生成器
# builder/features/index.html（機能一覧）＋ builder/features/<slug>/index.html（各機能）
# 共有CSS/JS: builder/features/assets/features.css / features.js
import base64, hashlib, html, os, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "builder", "features")
BASE = "https://dx-taro.com/builder/features"

CSS = r"""
:root{--bg:#fff;--soft:#f5f8fa;--tint:#eef6f4;--ink:#16211f;--ink2:#43534f;--ink3:#7b8b87;--line:#e2eae7;--teal:#0d9488;--deep:#0f766e;--orange:#ff5a00;--r:20px;--shadow:0 18px 50px rgba(13,60,54,.10);--font:"Zen Kaku Gothic New","Hiragino Kaku Gothic ProN","Yu Gothic UI",sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-weight:500;line-height:1.8}
.wrap{max-width:1120px;margin:auto;padding:0 24px}section{padding:72px 0}h1,h2,h3{font-weight:900;line-height:1.35;margin:0}p{margin:0}
header.site{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:10}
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
h1.agnostic-logo{font-family:'Orbitron','Zen Kaku Gothic New',sans-serif;font-size:clamp(34px,5.6vw,64px);font-weight:900;letter-spacing:.04em;line-height:1.05}
h1.agnostic-logo .silver{background:linear-gradient(180deg,#d7dee0 0%,#aebbc0 30%,#8b9aa1 52%,#c3ced2 74%,#9fb0b7 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 1px 1px rgba(20,50,55,.22))}
h1.agnostic-logo .ai{color:#ff7a1a}
h1.agnostic-logo .sub{font-family:var(--font);font-size:.42em;letter-spacing:0;color:var(--ink);vertical-align:middle;margin-left:.35em}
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
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:16px;background:#fff}
.table-wrap table{border:0;min-width:880px}
.ai-table td:first-child{font-weight:900;white-space:nowrap}
.mark{display:inline-block;border-radius:999px;padding:2px 11px;font-weight:900;font-size:.85rem;white-space:nowrap}
.referral-code{margin-top:12px;padding:10px 14px;background:#fff3e6;border:1px dashed var(--orange);border-radius:12px;font-weight:900}
.mark.ok{background:#e7f6ee;color:#0a7d42}.mark.ng{background:#f1f5f4;color:#64746f}.mark.mid{background:#fff3e6;color:#c25e00}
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

/* ---- Base一覧の上部をそのまま載せる（base-library） ---- */
.base-embed{background:#f4f5f7;color:#161a21;line-height:1.75;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding-bottom:44px}
.base-embed .wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.base-embed .latin{font-family:"Archivo","Zen Kaku Gothic New",sans-serif;letter-spacing:.08em}
.base-embed .lg-o{color:#ff6a00}.base-embed .lg-dot{color:#ff6a00;font-weight:900;font-size:1.12em}
.base-embed .idx-head{background:linear-gradient(180deg,#fff1de 0,#fff7eb 100%);color:#241a12;overflow:hidden;border-bottom:3px solid #ff6a00}
.base-embed .idx-head .wrap{padding-top:44px;padding-bottom:0}
.base-embed .idx-kicker{font-size:.8rem;font-weight:900;letter-spacing:.22em;color:#b34d00;margin:0 0 10px;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}.idx-logo{font-family:Inter,"Helvetica Neue",Arial,sans-serif;font-size:26px;font-weight:900;letter-spacing:-.02em;color:#241a12}.idx-brand-ja{font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif;font-size:clamp(19px,5.2vw,23px);font-weight:900;letter-spacing:.01em;color:#241a12}
.base-embed .idx-back{display:inline-flex;align-items:center;gap:6px;margin:0 0 20px;padding:7px 16px;border:1.5px solid #e8c39a;background:#fff;border-radius:999px;color:#8a4a00;font-weight:800;font-size:.9rem;text-decoration:none}
.base-embed .idx-back:hover{border-color:#ffb27a;color:#ffb27a}
.base-embed .idx-title{font-size:clamp(2rem,6vw,3.2rem);line-height:1.2;margin:0 0 14px;font-weight:900}
.base-embed .idx-title .o{color:#ff6a00}
.base-embed .idx-lead{max-width:44em;color:#5d4a38;margin:0 0 26px;font-size:1rem}.idx-lead strong{color:#241a12}
.base-embed .idx-lead strong{color:#241a12}
.base-embed .tape{background:#ff6a00;color:#fff;white-space:nowrap;overflow:hidden;transform:rotate(-1.2deg) scale(1.03);margin:6px -10px 0;box-shadow:0 6px 18px rgba(0,0,0,.25)}
.base-embed .tape-inner{display:inline-block;padding:7px 0;font-weight:800;font-size:.85rem;letter-spacing:.14em;animation:base-tape 30s linear infinite}
@keyframes base-tape{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.base-embed .head-space{height:34px;background:#fff7eb}
.base-embed .flow{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:-8px 0 8px}
.base-embed .flow-step{background:#fff;border:1px solid #dde1e7;border-radius:14px;padding:16px 18px;box-shadow:0 10px 30px rgba(15,39,64,.10)}
.base-embed .flow-step .n{font-family:"Archivo",sans-serif;font-weight:800;color:#ff6a00;font-size:1.3rem;line-height:1}
.base-embed .flow-step h3{margin:6px 0 4px;font-size:1rem}
.base-embed .flow-step p{margin:0;font-size:.88rem;color:#4c5563}
.base-embed .flow-more{display:flex;justify-content:flex-end;margin:0 0 14px}
.base-embed .idx-more{display:inline-flex;align-items:center;gap:8px;background:transparent;border:1.5px solid #ffb27a;color:#b34d00;font-weight:800;font-size:.92rem;padding:9px 20px;border-radius:999px;cursor:pointer;font-family:inherit;text-decoration:none}
.base-embed .idx-more:hover{background:rgba(255,106,0,.12)}
.base-embed .filters{display:flex;flex-wrap:wrap;gap:8px;margin:30px 0 18px}
.base-embed .chip{display:inline-flex;align-items:center;padding:6px 16px;border-radius:999px;border:1.5px solid #dde1e7;background:#fff;color:#4c5563;font-weight:700;font-size:.9rem;text-decoration:none;cursor:pointer}
.base-embed .chip[aria-pressed="true"]{background:#ff6a00;border-color:#ff6a00;color:#fff}
.base-embed .count-note{color:#4c5563;font-size:.9rem;margin:0 0 14px}
.base-embed .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:22px;padding-bottom:10px}
.base-embed .card{background:#fff;border:1px solid #dde1e7;border-radius:18px;overflow:hidden;box-shadow:0 10px 30px rgba(15,39,64,.10);display:flex;flex-direction:column;padding:0;transition:transform .25s ease}
.base-embed .card:hover{transform:translateY(-4px)}
.base-embed .card .thumb{position:relative;aspect-ratio:16/9;overflow:hidden;background:#eceef1}
.base-embed .card .thumb img{width:100%;height:100%;object-fit:cover;display:block;animation:base-drift 9s ease-in-out infinite}
.base-embed .card:nth-child(2n) .thumb img{animation-delay:-3s}.base-embed .card:nth-child(3n) .thumb img{animation-delay:-6s}
@keyframes base-drift{0%,100%{transform:scale(1) translateY(0)}50%{transform:scale(1.06) translateY(-4px)}}
.base-embed .card .no{position:absolute;top:12px;left:12px;background:rgba(10,16,24,.78);color:#fff;font-family:"Archivo",sans-serif;font-weight:800;font-size:.78rem;letter-spacing:.12em;padding:4px 10px;border-radius:6px}
.base-embed .card .body{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.base-embed .tags{display:flex;flex-wrap:wrap;gap:6px}
.base-embed .tag{font-size:.74rem;font-weight:700;padding:2px 9px;border-radius:999px;background:#eceef1;color:#4c5563;margin-left:0}
.base-embed .tag.hot{background:#ffe8d6;color:#b34d00}
.base-embed .card h2{font-size:1.3rem;margin:2px 0 0;line-height:1.35}
.base-embed .card .catch{font-weight:700;margin:0;color:#161a21}
.base-embed .card .desc{color:#4c5563;font-size:.9rem;margin:0;flex:1}
.base-embed .card .meta{font-size:.82rem;color:#4c5563;border-top:1px dashed #dde1e7;padding-top:10px;margin:0}
.base-embed .card .meta b{color:#161a21}
.base-embed .open-btn{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:6px;background:#ff6a00;color:#fff;font-weight:800;text-decoration:none;border-radius:10px;padding:10px 14px;font-size:.98rem;border:1.5px solid transparent;cursor:pointer;font-family:inherit;width:100%}
.base-embed .open-btn:hover{filter:brightness(1.07)}
.base-embed .card .open-btn.ghost{background:transparent;border:1.5px solid #0f2740;color:#0f2740}
.base-embed .card .open-btn.contact{border-color:#ff6a00;color:#b34d00}
.base-embed .base-all{text-align:center;margin-top:26px}
@media(max-width:860px){.base-embed .flow{grid-template-columns:1fr}.base-embed .cards{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.base-embed .tape-inner,.base-embed .card .thumb img{animation:none}}

@media(max-width:860px){.grid,.grid2,.steps{grid-template-columns:1fr}.nav nav{display:none}section{padding:56px 0}table{font-size:.88rem}th,td{padding:11px 10px}.contact-form{padding:26px 20px}}
@media(max-width:640px){.wrap{padding:0 18px}.nav{gap:12px;padding:10px 0}.logo{white-space:nowrap;font-size:.95rem}.nav .btn{margin-left:auto;min-height:40px;padding:8px 16px;white-space:nowrap;font-size:.92rem}.base-embed .tape-inner,.base-embed .card .thumb img{animation:none}.base-embed .card:hover{transform:none}}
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
      window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"generate_lead",contact_source:"features"});
      if(status)status.textContent="送信しました。ありがとうございます。返信はメールでお送りします。";
      timer=setTimeout(close,1800);
    });})
    .catch(function(err){if(status)status.textContent=err.message||"送信に失敗しました。時間をおいてもう一度お試しください。";})
    .then(function(){if(btn)btn.disabled=false;});
  });
})();
"""

GTM = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-MV2Q72HJ');</script>
<!-- End Google Tag Manager -->"""

def head(title, desc, url, orbitron=False, shippori=False):
    font = "Zen+Kaku+Gothic+New:wght@500;700;900" + ("&family=Orbitron:wght@800;900" if orbitron else "") \
        + ("&family=Shippori+Mincho+B1:wght@600;800" if shippori else "")
    return f"""<!doctype html>
<html lang="ja"><head>
{GTM}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="light">
<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">
<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">
<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">
<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">
<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">
<title>{html.escape(title)}｜DX-taro じぶんでサイト作成</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}｜DX-taro じぶんでサイト作成">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={font}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/builder/features/assets/features.css">
</head><body>
<header class="site"><div class="wrap nav"><a class="logo" href="/builder/">DX-taro <b>じぶんでサイト作成</b></a>
<nav><a href="/builder/">紹介ページ</a><a href="/builder/features/">機能一覧</a><a href="https://dx-taro.com/base/">Base一覧</a><a href="https://dx-taro.com/parts/?v=20261226">部品カタログ</a></nav>
<a class="btn primary" style="min-height:44px;padding:8px 22px" href="https://dx-taro.web.app/signup">申し込む</a></div></header>
"""

FOOT = """
<section class="cta"><div class="wrap">
<h2>思いついたら、話すだけ。</h2>
<p class="lead">あなたのサイトは、あなたの言葉から生まれます。機能はプランで分けていません。主な違いはサイト数・ページ数・試作枠です。</p>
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
<button class="btn primary" type="submit">問い合わせする</button>
<p class="contact-note" id="contactStatus" role="status"></p>
</form></div>
<footer><div class="wrap">
<div>DX-taro じぶんでサイト作成<br>運営：Everyone's合同会社</div>
<div><a href="/builder/">紹介ページ</a> ／ <a href="/builder/features/">機能一覧</a> ／ <a href="https://dx-taro.com/base/">Base一覧</a> ／ <a href="https://dx-taro.com/parts/?v=20261226">見せ方部品カタログ</a><br>
<a href="/builder/privacy/">プライバシーポリシー</a> ／ <a href="/builder/terms/">利用規約</a> ／ <a href="/builder/tokushoho/">特定商取引法に基づく表記</a> ／ <a href="/builder/security/">セキュリティ</a></div>
</div></footer>
<script src="/builder/features/assets/features.js"></script>
</body></html>
"""

CHAPTERS = [
    ("make", "01 ／ サイトを作る", "サイト編集画面はありません。話して、見て、公開する。",
     "完成見本（Base）を選ぶか、作りたいイメージをお使いのAIに伝えるだけ。プレビューを見ながら話せば、移動も変更も追加も、ことばで進められます。"),
    ("media", "02 ／ 素材の管理", "写真も動画もPDFも、番号でAIに言える。",
     "素材はサイト用・店舗用の一覧で管理し、フォルダに入れるとA-1のように番号が付きます。「サイト用のA-1を使って」と、そのままAIに指定できます。"),
    ("shop", "03 ／ お店の機能", "サイトに、お店の機能も付いてきます。",
     "予約・POSレジ・モバイルオーダーなど、業種タイプに合った機能が表示されます。お客さん向けの受付は、サイト公開とお店機能ONで始まります。"),
    ("types", "04 ／ 業種タイプ", "業種を選ぶと、要らない機能は出てきません。",
     "予約・メニュー・会計の形は、どの業種もよく似ています。だから、業種ごとに要らないものを削る形にしました。ライトは申し込み時に選んだタイプで固定です。"),
    ("pay", "05 ／ カード決済", "お店の対面はSquare、ネット販売やサブスクはStripe。",
     "飲食などの対面の単発決済はSquareがおすすめです。カードは2.5%※で、電子マネーや交通系カードも使えます。ネット販売やサブスクはStripeが便利です。お金はどちらもお店自身のアカウントに直接入ります。"),
    ("plan", "06 ／ 料金との関係", "機能はプランで分けていません。",
     "主な違いは、作れるサイト数・ページ数・試作枠です。ライトは申し込み時に業種タイプを選び、そのタイプで固定です。"),
]
CH = {c[0]: c for c in CHAPTERS}

# slug, chapter, icon, title, lead, points[(h,p)], steps[(h,p)], say[], note, related[], extra_html
F = []
def feat(*a): F.append(a)

feat("agnostic-ai","make","AI","AGNOSTIC AI（AI連携）",
 "このシステム自体はAIを呼びません。管理画面でAI窓口をONにし、AI連携URLを発行して、お使いの対応AIへ渡します。対応AIが窓口（API）へ接続して、サイト作りを進めます。",
 [("AIが窓口から作る","つないだAIは、サイトとページの作成・更新、素材やお店機能の設定など、窓口でできる範囲の作業を行います。サイト編集画面で部品を並べるのではなく、お使いのAIで話して進めます。"),
  ("説明書はAI側が読み込む","説明書はAI側が読み込むので、「どうやって公開するの？」と聞けば、その場で答えてくれます。マニュアルを探す必要がありません。"),
  ("AI課金は無料枠でほぼ足ります","接続はMCP不要のAI連携URL方式なので、無料枠のAIでもそのまま繋がります。日常のサイト更新は、無料枠の範囲で進められることがほとんどです。画像や動画を大量に作る場合は、有料プランが必要になることがあります。AIの利用料はお使いのAIサービスの料金がそのままかかり、このシステムがAI利用料を請求することはありません。その分、月額自体を抑えてあります。"),
  ("AIへ渡る範囲を絞る","AIが読んだ情報は、そのAIの会社へ渡ります。窓口では、予約は名前・時間・人数だけ、問い合わせは名前・件名・日時・未読／既読だけを返し、電話番号やメールアドレス、問い合わせ本文は返しません。")],
 [("AI窓口をONにして、AI連携URLを発行する","コンソールのAI連携画面「AI-DXシステム（AI窓口）」で「AI窓口をONにする」にチェックを入れ、「AI連携URLを発行」ボタンを押します。"),
  ("AI連携URLをAIに渡す","お使いの対応AIに、AI連携URLを渡します。<br>AI連携URLをコピーボタンでコピーして、お使いのAIに渡してください。"),
  ("AIが接続を確認してから話す","AIは説明書を読み、接続を確認して、サイト一覧と進捗メモを読んで現状を報告します。その後、作りたいサイトを話し、管理画面のプレビューで確認します。公開は「公開して」と明示したときだけです。")],
 ["どうやって公開するの？","美容室のサイトを作りたい。まず構成を提案して","プレビューで指した見出しを、もっと大きくして"],
 "説明書のURLを読んで窓口（API）へ接続できる対応AIで使えます。すべてのAIで使えるわけではありません。AI連携URLは他の人に渡さないでください。不要になったキーは管理画面で無効にでき、AI窓口自体もOFFにできます。",
 ["base-library","preview","parts"],
 """<div class="sec-head" id="usable-ai" style="scroll-margin-top:90px"><h2>使えるAI</h2><p>窓口に繋いでサイト作りを任せられるAIと、素材作りや相談に併用できるAIをまとめました。接続が「○」のAIは、AI連携URLを渡してサイト作りを進められます。「×」のAIは窓口には繋がらないので、画像素材を作ったり、文章を考えたりする用途で併用してください。</p></div>
<div class="table-wrap"><table class="ai-table">
<tr><th>AI</th><th>窓口への接続</th><th>料金の目安</th><th>画像</th><th>動画</th><th>使える範囲</th></tr>
<tr><td>Muse</td><td><span class="mark ok">○ 繋がります</span></td><td>無料あり<br>Power $20/月〜</td><td>○ 無料枠内でも作れます</td><td>○ 無料枠内でも作れます</td><td>サイト作りを任せられます。画像・動画の素材作りも同じAIで進められます。<br><br>１週間１億トークンが無料枠で使えるため、１つのサイトならほとんどの作業を無料枠で賄えます。<br>今なら登録時に下記の紹介コードで１０億トークンが貰えます。<p class="referral-code">パーソナルAIエージェント「Muse」をチェックしてみよう。参加後48時間以内に[設定]で私のコードを利用すると、私たち両方が10億のMuseトークンを獲得できます。<br><br>コード: <span data-muse-referral-code>QHUJKD</span><br><a href="https://muse.ai/join" target="_blank" rel="noopener">https://muse.ai/join</a></p></td></tr>
<tr><td>Dola</td><td><span class="mark ok">○ 繋がります</span></td><td>無料あり<br>Plus ¥3,000/月〜</td><td>○ 制限付きの無料枠あり</td><td>○ 制限付きの無料枠あり</td><td>サイト作りを任せられます。AI連携URLを渡すだけで接続できます。<br><br>画像・動画の素材作りも同じAIで進められます。</td></tr>
<tr><td>Grok</td><td><span class="mark ok">○ 繋がります</span></td><td>無料あり<br>Plus ¥1,280/月〜</td><td>○ 制限付きの無料枠あり</td><td>Premium ¥5,280/月〜</td><td>サイト作りを任せられます。WebやXの検索も使えます。<br><br>画像や動画・音声などワンランク上の機能にしたい場合にGrokもオススメ。<br>デザイン性などにも長けております。</td></tr>
<tr><td>Gemini</td><td><span class="mark ng">× 繋がりません</span></td><td>無料あり<br>AI Plus $4.99/月〜</td><td>○ 無料枠でも作れます</td><td>AI Plus以上</td><td>窓口には繋がらないので、画像・動画の素材作りに併用する形です。AI提供元が、他のAPIとの接続を許可していないため、接続できません。</td></tr>
<tr><td>ChatGPT</td><td><span class="mark ng">× 繋がりません</span></td><td>無料あり<br>Go $8/月、Plus $20/月</td><td>○ 無料枠でも作れます</td><td>×</td><td>窓口には繋がらないので、画像・動画の素材作りに併用する形です。AI提供元が、他のAPIとの接続を許可していないため、接続できません。</td></tr>
<tr><td>Claude</td><td><span class="mark ng">× 繋がりません</span></td><td>無料あり<br>Pro $20/月</td><td>× 写真・イラスト生成なし</td><td>×</td><td>窓口には繋がらないので、画像・動画の素材作りに併用する形です。AI提供元が、他のAPIとの接続を許可していないため、接続できません。</td></tr>
</table></div>
<p class="note">料金・無料枠・画像や動画の可否は2026年12月時点の目安です。各AIの料金や仕様は変わることがあるので、申し込み前に公式ページで確認してください。AIが読んだ情報は、そのAIの会社へ渡ります。入力する情報の扱いは、各AIの規約も確認してください。</p>""")

feat("base-library","make","書","Base書庫（完成見本）",
 "業種ごとの完成見本が35件並んだ書庫です。ゼロから考えるのではなく、完成形に近い見本を開いて、自分の店の形に手直ししていくから速いのです。",
 [("一覧から開いて比べる","コンソールのBase一覧から見本を開いて、構成や雰囲気を比べられます。公開ページのBase一覧では上から7件が開け、その下は契約後に開けます。"),
  ("通常版と動画スクラブ版","見本によっては、通常版と動画スクラブ版を選んで開けます。採用したサイト全体が作成サイトに反映され編集が可能になります。この時点では、公開はされません。"),
  ("作成中のサイトから選んだ場合","先にサイトを作り、サイト一覧の「Base一覧」から見本を選んで「このサイトで作り始める」を押すと、今のページはすべて見本のページに置き換わります。今までページがあった場合は「現在のページはMY書庫に入れますか？」と確認が出て、「はい」でMY書庫に入れて切り替え、「保存しない」で保存されずに切り替え、「キャンセル」で元の編集サイトに戻ります。ページがまだ無い場合は、そのまま立ち上がります。"),
  ("手直しして自分の形にする","入れた直後は見本のままです。店名・写真・文章を替え、要らないページを消して、自分の形にしていきます。")],
 [("サイトを作る","まず土台になるサイトを作ります。"),
  ("Base一覧から選ぶ","サイト一覧の「Base一覧」で見本を開き、通常版／動画スクラブ版も比べて選びます。"),
  ("置き換えて手直しする","「このサイトで作り始める」で全ページを入れます。今のページがある場合は「はい／保存しない／キャンセル」の確認が出ます。ページがまだ無い場合はそのまま立ち上がります。入れたらAIと話して手直しします。")],
 ["この見本みたいな雰囲気で作りたい","見本のこの部分だけ取り入れて","店名と写真を替えて、要らないページは消して"],
 "プレビュー下の「Base書庫」は参照用で、そこからは採用できません。ページ編集では、見本の1ページだけを差し替えることもできます。",
 ["trial-my-library","parts","preview"],"")

feat("parts","make","部","部品カタログ",
 "見せ方の部品が326件、棚ごとに名前付きで並んでいます。AIはその見本を見て組み立てるので、気になった部品は名前で指定できます。",
 [("番号で指定できる","「P-21を入れて」と番号で言えます。横スライドカード、流れる画像帯、ビフォーアフター、FAQ、クーポンなど、見せ方の部品が揃っています。"),
  ("見本を見て組み立てる","部品カタログは見せ方の見本帳です。AIはカタログの見本を見て、ページに合わせて組み立てます。"),
  ("幅・角度・速さは言葉で","部品ごとに変えられる幅、大きさ、速さ、角度などはAIに言うと変えられます。横に流れる画像帯は「角度つけて」と言うと斜めにもなります。"),
  ("動きも見て選べる","部品カタログでは、実際の動きを見ながら選べます。マウスを当てると大きくなるカードなど、動きのある部品も揃っています。")],
 [("カタログを見る","部品カタログで、番号と名前、動きを確認します。"),
  ("番号で頼む","AIに「P-21を入れて。スタッフ紹介に使いたい」と伝えます。"),
  ("言葉で調整する","「もっと大きく」「角度つけて斜めに流して」と、言葉で調整します。")],
 ["P-21を入れて","横スライドカードを付けて。マウスを当てると大きくなるように","流れる画像帯を角度つけて斜めに"],
 "部品カタログは公開ページでも見られます：https://dx-taro.com/parts/?v=20261226",
 ["base-library","agnostic-ai","preview"],"")

feat("preview","make","◎","全画面プレビュー",
 "下書きの見た目を、大きいプレビューでそのまま確認できます。会話はお使いのAIで行い、AIが直すとプレビューへ自動で反映されます。",
 [("下書きを大きく見る","サイトを開いた画面の小さいプレビューから「大きいプレビューを見る」を押すと、全画面で確認できます。表示されるのは編集中の下書きです。"),
  ("見ながらAIに話す","管理画面の中にチャットはありません。プレビューで気になる場所を見ながら、お使いのAIに言葉で伝えます。直した内容はプレビューへ自動で反映されます。"),
  ("指した場所や色が伝わる","場所指定・自由範囲指定で指した場所、試した色、端末と向きはAIが読めます。「この感じで」が通じます。"),
  ("リンクや送信は止めてある","プレビューでは、ページ内リンクへの移動やフォーム送信は止めてあります。見た目の確認用で、予約や注文の動きは公開後に確認します。")],
 [("サイトを開く","コンソールのサイト一覧からサイトを開きます。"),
  ("大きいプレビューを見る","小さいプレビューの「大きいプレビューを見る」で全画面にします。"),
  ("AIに伝えて確認する","気になる場所をAIに伝え、直った姿をプレビューで確認します。公開はプレビューを閉じて「公開する」を押すか、AIに「公開して」と明示します。")],
 ["この見出し、もっと大きく","写真を明るくして","予約ボタンを右上に"],
 "",
 ["range-select","color-palette","device-preview"],"")

feat("range-select","make","▣","範囲選択",
 "気になる場所は、大きいプレビューで指してAIに共有できます。要素そのものを指す「場所指定」と、自由な四角で囲む「自由範囲指定」があります。",
 [("場所指定で要素を指す","「場所指定」を押して要素をクリックすると、その要素の名前や文字、位置がAIに伝わります。見出しやボタンなど、ぴたりと指したいときに使います。"),
  ("自由範囲指定で囲む","「自由範囲指定」を押してドラッグすると、自由な長方形で囲めます。AIに伝わるのは、表示範囲に対する範囲の位置です。"),
  ("解除も簡単","下に出る指定チップの「解除」で消せます。自由範囲指定では、小さくドラッグしても解除できます。"),
  ("プレビューは指定専用","範囲選択は場所をAIに共有する道具で、プレビュー自体でサイトを変更することはありません。変更はAIとの会話で行います。")],
 [("大きいプレビューを開く","直したいサイトの大きいプレビューを開きます。"),
  ("場所指定か自由範囲指定を選ぶ","要素をクリックするか、ドラッグで囲みます。"),
  ("AIに伝える","「ここを明るくして」と言えば、指した場所のことだとAIに伝わります。")],
 ["ここを明るくして","この部分、要らない","ここに写真を入れて"],
 "",
 ["preview","color-palette","agnostic-ai"],"")

feat("color-palette","make","◐","カラーパレット",
 "大きいプレビューの「カラー」から、全体のテーマ色と、指した場所だけの色を試せます。色は試し表示だけで、保存されません。",
 [("全体と部分、両方試せる","「全体」はページ全体の色がテーマに寄り、「部分」は場所指定・自由範囲指定で選んだ場所だけに色を試します。"),
  ("写真そのものは変わらない","変わるのは背景・見出し・ボタンなどページ側の色です。写真や動画そのものの色は変わりません。"),
  ("小窓は自由に動かせる","カラーの小窓はつかんで自由に動かせます。プレビューの邪魔にならない場所に置いて、話しながら色を試せます。"),
  ("開いたままAIに伝える","試した色は保存されず、大きいプレビューを閉じると元に戻ります。反映したいときは、開いたままAIに「この感じで」と伝えてください。")],
 [("カラーを開く","大きいプレビュー上部の「カラー」を押します。"),
  ("全体か部分で色を試す","全体のテーマ色か、指した場所だけの色を試します。"),
  ("AIに伝える","プレビューを開いたまま「この感じで」と言えば、試した色をAIが読み取って反映します。")],
 ["この感じで","全体の色を深緑に寄せて","指したボタンだけ明るくして"],
 "試し表示の色は保存されません。閉じると元に戻るので、開いたままAIに伝えてください。",
 ["preview","range-select","device-preview"],"")

feat("device-preview","make","▭","端末プレビュー切替",
 "パソコン／タブレット／スマホ表示を切り替えて見られます。タブレットは横長が基本で、スマホとタブレットは縦向き・横向きも切り替えられます。",
 [("端末の枠で見る","端末ごとの枠に収まるよう縮小表示され、中だけがスクロールします。その端末で見た姿に近い形で確認できます。"),
  ("縦向き・横向きも切り替え","スマホとタブレットは、縦向き／横向きボタンで切り替えられます。タブレットは横長が既定、スマホは縦向きが既定で、端末ごとに向きを覚えます。"),
  ("どの端末で見ているか伝わる","今どの端末・どの向きで見ているかはAIに伝わります。「スマホで見ると崩れてる」と言えば、その条件で直します。"),
  ("1つずつ切り替えて見る","PC・タブレット・スマホは、1つずつ切り替えて確認します。小さいプレビューでも大きいプレビューでも切り替えられます。")],
 [("端末を選ぶ","プレビュー上部のPC／タブレット／スマホボタンで切り替えます。"),
  ("向きを切り替える","スマホ・タブレットでは縦向き／横向きボタンで向きを変えられます。"),
  ("AIに伝える","気になる崩れがあれば、そのままAIに伝えます。")],
 ["スマホで見ると文字が小さい","タブレット横長で見て、ここを直して"],
 "",
 ["preview","range-select","color-palette"],"")

feat("publish-history","make","↺","公開とバージョン履歴",
 "公開のたびに履歴が残ります。履歴から戻すと下書きがその版に置き換わり、改めて公開するとお客様のページに反映されます。",
 [("公開はボタンか「公開して」","サイト画面の「公開する」を押すか、AIに「公開して」と明示したときだけ公開されます。試作は公開できません。"),
  ("履歴は公開した時点だけ","公開のたびに、そのときの状態が日時とページ数で履歴に残ります。未公開の下書き変更は履歴に残りません。"),
  ("戻すのは下書きの置き換え","バージョン履歴の「この版に戻す」を押すと、今の下書きがその版に置き換わります。公開中のページは、改めて公開するまで変わりません。"),
  ("下書きと公開は別","編集中の内容は下書きで、公開中のページとは別です。公開するまで、お客様が見るページは変わりません。")],
 [("プレビューで確認","下書きの見た目を大きいプレビューで確認します。"),
  ("公開する","「公開する」を押すか、AIに「公開して」と明示します。"),
  ("戻したくなったら","バージョン履歴で「この版に戻す」を押し、内容を確認して改めて公開します。")],
 ["公開して","公開はまだしないで"],
 "バージョン履歴から戻す操作は管理画面で行います。戻すと今の下書きは置き換わるので、残したい下書きは先にMY書庫へ入れてください。",
 ["preview","trial-my-library","custom-domain"],"")

feat("trial-my-library","make","書","試作枠とMY書庫",
 "公開できない試作枠で、別の案を気軽に試せます。MY書庫に入れたサイトやページはプランの上限に数えず残せますが、入れる操作は移動です。",
 [("試作は、本番とは別枠","試作枠は公開用サイト数とは別にあります。ライトでも本番1サイト＋試作1個。空き枠も含めて「あなたのサイト」一覧に並ぶので、空きがひと目で分かります。ページ数は本番と試作の合計で数えます。"),
  ("昇格・戻すには空きが要る","試作を本番にするには本番枠の空きが、本番を試作に戻すには試作枠の空きが必要です。本番にしても自動では公開されず、改めて公開します。本番を試作に戻すと公開は止まります。"),
  ("MY書庫は移動して保管","サイトやページをMY書庫に入れると、元の場所からは外れて上限に数えなくなります。サイトは取り出すと新しい下書きとして戻り、元の公開URLは戻りません。ページは何度でも取り出せます。"),
  ("開き替えて比べる","本番と試作は一覧に並びますが、開けるのは1サイトずつです。開き替えて見比べられます。")],
 [("試作を作る","サイト一覧の試作枠から「＋ 試作を作る」を押します。本番とは別に作れます。"),
  ("開き替えて比べる","本番と試作を開き替えて見比べます。"),
  ("本番にする・書庫へ入れる","気に入ったら「本番にする」を押し、改めて公開します。残しておきたいものはMY書庫へ移動します。")],
 ["別の案も試作で作って","この試作を本番にして","書庫のページをこのサイトに入れて"],
 "試作枠の数はプランで変わります（ライト1・スタンダード1・プロ3・プロマックス5）。ページ数は本番と試作の合計です。MY書庫の中は上限に数えません。",
 ["base-library","publish-history","pricing"],"")

feat("custom-domain","make","名","独自ドメイン特典",
 "独自ドメインはアカウントに1つ、特典として申し込めます。契約後、サイト設定から希望を出し、運営が取得・設定します。",
 [("アカウントに1つ、特典","独自ドメインは、プランによらずアカウントごとに1つ特典として申し込めます。"),
  ("契約後にサイト設定から","申し込みは契約後、サイト設定の「独自ドメイン申し込み」から行います。取りたい名前の空き候補は、AIに探してもらえます。"),
  ("運営が取得・設定する","候補を入れて申し込むと、運営が取得と設定を行います。設定が終わるまでは、通常の公開URLのままです。")],
 [("候補をAIに探してもらう","取りたい名前をAIに言って、空いている候補を出してもらいます。"),
  ("サイト設定から申し込む","「独自ドメイン申し込み」に希望と候補を入れて申し込みます。"),
  ("設定完了を待つ","状態が設定完了になると、独自ドメインで公開できます。")],
 ["独自ドメインの候補を探して","この名前で空いているドメインある？"],
 "独自ドメイン特典はアカウントに1つです。取得・設定が終わるまでは通常の公開URLで公開されます。",
 ["publish-history","pricing","agnostic-ai"],"")

feat("images","media","画","画像管理・編集",
 "画像・動画は合わせて1サイト300MBまで（上位プランはサイト数分を合算）。フォルダに入れるとA-1のような番号が付き、AIに指定できます。",
 [("サイト用と店舗用で分かれる","画像一覧はサイト用と店舗用に分かれ、商品写真は店舗用一覧に入ります。フォルダに入れた画像はA-1、A-2、入っていない画像はただの数字で表示されます。"),
  ("番号は並びで変わる","番号は現在の並びで振り直されるため、削除や移動で変わることがあります。AIに言うときは「サイト用のA-1（店内）」のように、一覧と名前も一緒に伝えると確実です。"),
  ("その場で編集","各画像の「✏️ 編集」から、切り抜き・回転・反転・明るさ・コントラスト・鮮やかさ・色調・サイズを変更できます。範囲選択を「AIに『ここ』を指定」に切り替えると、場所をAIに共有できます。"),
  ("保存は2通り","「新しい画像として保存」すると元の写真も残ります。「上書き保存」すると番号が枝番（A-5→A-5-1）になり、前の状態は一覧から戻せません。")],
 [("アップロードする","サイト用か店舗用の一覧にアップロードし、必要ならフォルダに入れます。"),
  ("編集する","「✏️ 編集」で調整し、新しい画像として保存するか上書き保存かを選びます。"),
  ("番号で頼む","AIに「サイト用のA-1（店内）をトップに使って」と伝えます。")],
 ["サイト用のA-1をトップに使って","この写真、明るくして","店舗用のA-1を商品写真に付けて"],
 "容量は画像・動画合わせて1サイト300MBまで（上位プランは合算）、画像1件5MBまでです。コンソールからアップロードすると長辺1600pxへ縮小されます。転送量は1サイト月30GBまで（合算）です。",
 ["videos","pdf","parts"],"")

feat("videos","media","動","動画管理",
 "動画も同じ300MBの容量の中で使えます。本数の上限はありません。フォルダに入れるとA-1のような番号が付き、AIに指定できます。編集もAIに頼めます。",
 [("サイト用と店舗用で分かれる","動画一覧はサイト用と店舗用に分かれます。フォルダに入れた動画はA-1、A-2、入っていない動画はただの数字で表示されます。番号は並びで変わることがあります。"),
  ("AIにそのまま指定","「サイト用のA-1をトップに置いて。自動再生で音はなしで」のように、置き方までAIに伝えられます。"),
  ("編集はAIが加工して保存","短く切る、字幕を付ける等の編集は、AIが元動画を取り出して加工し、新しい動画として保存します。上書き保存すると番号が枝番になります。"),
  ("形式に注意","mp4・webm・movに対応していますが、サイトで確実に再生できるのはmp4です。movはブラウザにより再生できない場合があります。")],
 [("アップロードする","サイト用か店舗用の一覧にアップロードし、必要ならフォルダに入れます。"),
  ("番号で頼む","AIに、どの動画をどこに、どう再生するか伝えます。"),
  ("編集を頼む","短く切る等の編集はAIに頼み、新しい動画として保存してもらいます。")],
 ["サイト用のA-1をトップに置いて。自動再生で音はなしで","A-1の動画を短く切って"],
 "動画は画像と同じ容量枠（1サイト300MB、上位プランは合算）の中で、1本20MBまでです。",
 ["images","pdf","preview"],"")

feat("pdf","media","文","PDF管理",
 "会社案内・料金表・メニュー表などのPDFを読み込むと、AIが資料として読んでページ作りや商品登録に使えます。PDFへのリンクをサイトに置くこともできます。",
 [("AIが資料として読む","読み込んだPDFは、AIが中身を読んでページ作成や商品登録に使えます。資料に無いことは勝手に足さず、内容を確認してから進めます。"),
  ("サイト用と店舗用で分かれる","PDF一覧はサイト用と店舗用に分かれます。フォルダに入れたPDFはA-1、A-2、入っていないPDFはただの数字で表示されます。"),
  ("リンクも置ける","メニュー表や資料のPDFへのリンクを、サイトのページに置くこともできます。")],
 [("PDFを読み込む","「＋ PDFを読み込む」から、サイト用か店舗用の一覧に読み込みます。"),
  ("AIに読ませる","「A-1のPDFを読んでトップページ作って」と伝えます。"),
  ("リンクを置く","必要なページにPDFへのリンクを置くよう頼めます。")],
 ["A-1のPDFを読んでトップページ作って","PDFのメニュー表から商品登録して","このPDFへのリンクをメニューページに置いて"],
 "PDFはサイト用・店舗用合わせて1サイト100件まで、1件10MBまでです。",
 ["images","menu-sheet","videos"],"")

def scr(title, sub, rows):
    r = "".join(f'<div class="row"><span>{a}</span><span class="{c}">{b}</span></div>' for a,b,c in rows)
    return f'<div class="scr"><div class="scr-bar"><span>{title}</span><small>{sub}</small></div><div class="scr-in">{r}</div></div><p class="note">画面は架空のお店のデモです。</p>'

feat("reservation","shop","予","予約・予約管理",
 "予約フォームはお店専用の画面で、サイトの予約ボタンから開きます。サイトを公開してお店機能をONにすると受け付けます。",
 [("時間枠で受け付ける","受付は「17:00〜19:00で10人まで」のような時間枠単位です。枠は最大24件まで作れます。初期の昼・夜の枠が入っているので、自店の時間と人数に直してください。"),
  ("予約管理画面で見る","予約管理は管理画面とは別の画面で、カレンダーと一覧で見られます。件数のバッジでその日の混み具合が分かり、1日を選ぶと枠ごとの残り人数が出ます。"),
  ("期間を選んで印刷","1日分でも、期間を選んでまとめてでも印刷できます。来店済み・キャンセルの操作も予約管理画面で行います。"),
  ("できないことも先に","定休日・曜日別・受付締切の設定はありません。お客さん側の変更・キャンセルや確認メールもありません。予約は90日先まで受け付けます。")],
 [("業種タイプと枠を設定する","予約を使う業種タイプで、受付の時間枠と人数を設定します。AIに頼んで設定することもできます。"),
  ("公開してお店機能をONにする","サイトを公開し、お店機能をONにすると受け付けます。サイト側に予約ボタンも置きます。"),
  ("予約管理画面で見る","入った予約は予約管理画面のカレンダーと一覧で確認します。")],
 ["予約枠を17時から19時まで10人で設定して","明日の予約を教えて"],
 "AIが読める予約は名前・時間・人数だけです。電話番号や備考はAIに渡りません。予約だけ型・飲食型・予約会計型で使えます。",
 ["nomination","pos","industry-types"],
 scr("予約管理","カレンダーと一覧",[("<b>17:00〜19:00</b>　田中様・2名　電話番号あり","予約済み","badge"),("<b>17:00〜19:00</b>　鈴木様・4名　電話番号あり","予約済み","badge"),("<b>19:00〜21:00</b>　佐藤様・6名　電話番号あり","予約済み","badge")]))

feat("pos","shop","レ","POSレジ",
 "タブレットがそのままレジに。飲食型では席ごとの注文と会計、美容・整体などの予約会計型ではメニューを選んでその場で会計します。",
 [("席ごとの注文と会計","飲食型では、席ごとに注文と未会計合計が並びます。モバイルオーダーや店員用オーダーの注文もここに集まります。予約会計型では席は出ず、メニューを選んで会計します。"),
  ("支払い方法を記録する","現金などは、支払い方法を記録して会計を閉じます。お店の対面の単発決済はSquareがおすすめで、POSのボタンからSquare POSアプリへ飛んで決済し、終わると会計済みになります。ネット販売やサブスクはStripeが便利です。"),
  ("領収書・レシート","領収書が要る場合は、会計前に「領収書も出す」にチェックして宛名を入れると、レシートと一緒に出ます。会計後はお客さんの画面にもレシートが出て保存できます。"),
  ("問い合わせもここに","サイトの問い合わせは、メールとPOS画面のお問い合わせ受信一覧の両方に届きます。未読のお知らせも出ます。")],
 [("商品をAIに登録してもらう","商品はAIに「ラーメン800円で登録して」と頼んで登録します（価格は税込）。写真は管理画面の商品一覧から付けられます。"),
  ("会計する","飲食型では席を選んで、予約会計型ではメニューを選んで会計します。"),
  ("領収書を出す","必要な場合は会計前にチェックし、宛名を入れてから会計します。")],
 ["ラーメン800円で登録して","今日の売上を教えて"],
 "レシートプリンターはお店側でご用意ください。印刷できるのはレジ端末がプリンターとして認識できる機種で、iPad／iPhoneはAirPrint対応機だけです。用紙は80mm標準・A4両対応です。画面の色・配置は組み合わせから選べ、AIによる追加調整は他のお店画面にも効く場合があります。",
 ["mobile-order","staff-order","card-payment"],
 scr("POSレジ","本日売上 ¥11,580・未会計3件",[("<b>カウンター1</b>　刺身盛り合わせ ×1、焼き餃子 ×2","¥2,540","amt"),("<b>ボックス1</b>　海老の天ぷら ×2、握り盛り合わせ ×1","¥2,840","amt"),("<b>座敷</b>　宴会コース ×1、ドリンク ×6","¥6,200","amt")]))

feat("mobile-order","shop","注","モバイルオーダー",
 "飲食型で使えます。席のQRコードを読み取るだけで、お客さんのスマホから注文できます。アプリのインストールは要りません。",
 [("QRを読むだけ","席のQRコードをお客さんのスマホで読むと、注文画面が開きます。アプリは要りません。売り切れ商品はメニューに出ません。"),
  ("注文はそのままレジへ","注文はPOSレジに届きます。その席の現在の合計（店員が入れた分も含みます）と注文履歴も、お客さんの画面で見られます。"),
  ("お会計はレジで","注文時は決済されません。お会計はレジで行います。お客さん側の注文取消はありません。"),
  ("ガチャやクーポンも","当たり・ガチャ・クーポンは、機能をONにして商品ごとに付けられます。サービス品の原価はお店の負担で、クーポンは画面を見せてもらって対応する形です。")],
 [("席を登録する","席の種類と数量を登録して保存すると、席ごとのQRが出ます。"),
  ("商品を登録してQRカードを置く","商品をAIに登録してもらい、QRカードを印刷して席に置きます。"),
  ("公開してお店機能をONにする","サイトを公開してお店機能をONにすると、注文を受け付けます。")],
 ["モバイルオーダーの色を変えて","人気メニューを上に並べて"],
 "画面の色・配置は組み合わせから選べます。AIによる追加調整は、店員用オーダーや予約フォームにも効く場合があります。",
 ["pos","staff-order","gacha-coupon"],
 scr("モバイルオーダー","カウンター1・現在の合計 ¥2,060",[("旬魚の刺身盛り合わせ ×1","¥1,580","amt"),("焼き餃子 ×1","¥480","amt"),("<b>現在の合計</b>　お会計はレジでお願いします","¥2,060","amt")]))

feat("staff-order","shop","員","店員用オーダー（スタッフ注文）",
 "飲食型で使えます。店員さんが席を選んで注文を入れる画面です。口頭や電話で受けた注文も、ここから入れられます。",
 [("席を選んで注文","左上の「席番号を選ぶ」から席を選び、メニューから注文を入れます。席一覧には未会計金額が出て、注文履歴は別画面で見られます。テイクアウト等も選べます。"),
  ("POSには「店員」と表示","店員用オーダーの注文はPOS側に「店員」からの注文として表示されるので、お客さんの注文と区別できます。会計はPOSで席ごとにまとめて行います。"),
  ("1つのQRを複数端末で","店員用オーダーのQRは1つで、複数の端末から使えます。どの端末でも、お店の管理画面と同じアカウントでログインして使います。店員ごとのアカウントはありません。"),
  ("ガチャ等の対象外","店員が入れた注文は、当たり・ガチャ・クーポンの対象外です。")],
 [("店員用オーダーを開く","QRかPOS画面の「店員用オーダーを開く」から開き、ログインします。"),
  ("席を選ぶ","注文を受けた席を選びます。"),
  ("注文を入れる","商品を選んで注文を入れると、POSに届きます。")],
 ["店員用オーダーの入口を教えて"],
 "見た目の色・配置はモバイルオーダーと共通設定です。",
 ["pos","mobile-order","qr-print"],
 scr("店員用オーダー","席を選んで注文",[("<b>カウンター2</b>　未会計","¥1,330","amt"),("<b>カウンター3</b>　未会計","¥980","amt"),("<b>テイクアウト等</b>","注文なし","badge")]))

feat("nomination","shop","指","指名予約",
 "予約会計型・指名あり（美容室・理容室、ネイル、マツエク向け）で使えます。担当スタッフを登録すると、お客さんが予約のときに指名できます。",
 [("担当を登録する","担当スタッフの名前を登録すると、予約フォームに「担当の指名」が出ます。登録は管理画面でも、AIに名前を伝えてもできます。"),
  ("担当1人1枠1組","同じ予約枠で、同じ担当への予約は1組までです。埋まっている担当はその枠では選べなくなります。"),
  ("指名なしの1名は自動割当","指名なしの1名予約は、空いている担当に自動で割り当てられます。2名以上は担当が付かない形です。"),
  ("管理画面にも担当名","予約管理・印刷・AIへの一覧にも担当名が出ます。電話番号や備考はAIに渡りません。")],
 [("業種タイプを確認する","「予約会計型・指名あり」で使えます。ライトは契約時に選んだタイプ固定です。"),
  ("予約枠と担当を登録する","受け付ける時間枠と人数を設定し、担当スタッフの名前を登録します。"),
  ("予約を受ける","サイトを公開してお店機能をONにすると、お客さんが指名して予約できます。")],
 ["担当スタッフに山田・佐藤・鈴木を登録して","今日の指名予約を教えて"],
 "担当の出勤日・時間帯や、メニューごとの所要時間の設定はありません。全担当が全枠で受け付ける扱いです。予約枠は重ならないように設定してください。",
 ["reservation","industry-types","pos"],"")

feat("menu-sheet","shop","品","メニュー表作成",
 "飲食型と予約会計型で使えます。登録した商品をカテゴリごとに並べ、写真付きのメニュー表として印刷・PDFで出せます。印刷レイアウトは決まった形です。",
 [("登録済みの商品と写真で","POSやモバイルオーダー用に登録した商品を使います。二重登録は要りません。写真を付けた商品はその写真で、写真がない商品は見本絵で出ます。"),
  ("AIが整えるのは中身","商品・カテゴリ・並び・写真はAIに頼んで整えられます。印刷はA4固定、カテゴリ見出し＋写真カード3列の決まったレイアウトで、色や書体をAIで変える形ではありません。"),
  ("売り切れは載らない","売り切れ・非表示にした商品は載りません。カテゴリを付けると、その見出しごとに並びます。予約会計型では施術・サービスメニュー表として印刷できます。")],
 [("商品をAIに登録してもらう","商品名と価格をAIに伝えて登録します。写真はAIに頼むか、商品一覧から付けられます。"),
  ("カテゴリと写真を整える","カテゴリ分けや写真の有無をAIと確認します。"),
  ("印刷する","「メニュー表を作る（印刷）」から印刷画面を開き、印刷・PDF保存します。")],
 ["メニュー表を作る前に、カテゴリと写真を確認して","値段を変えたのでメニュー表を作り直して"],
 "",
 ["pos","mobile-order","pdf"],"")

feat("gacha-coupon","shop","当","当たり・ガチャ・クーポン",
 "飲食型のモバイルオーダーで使えます。席QRを読み込んだ時や、対象商品を注文した時に、当たり・ガチャ・クーポンを出せます。",
 [("きっかけは来店と注文","「来店」は席QRを読み込んでモバイルオーダーを開いた時、「注文」は対象商品を頼んだ時です。POSレジや店員用オーダーの注文は対象外です。"),
  ("当たりはサービス品、クーポンはカード","当たり・ガチャではサービス品が0円で注文に入ります。クーポンは次回使えるカードとして出ます。割引の自動適用はなく、画面を見せてもらってお店で対応します。"),
  ("期間は発行できる期間","設定できる期間は、バッジ表示とクーポン発行の期間です。発行後の使用期限や使用済み管理はありません。"),
  ("使い方はAIに聞ける","「このガチャ、どう使うの？」とAIに聞けば、お店のメニューに合わせた具体的な案を出してくれます。")],
 [("機能をONにする","当たり・ガチャ・クーポンのうち、使うものをONにします。最初はすべてOFFです。"),
  ("商品ごとに付ける","AIに「ラーメンに10%で味玉サービスの当たり」のように頼んで、確率・サービス品・期間を商品ごとに付けます。"),
  ("AIに案を聞く","使い方に迷ったら、AIに具体案を出してもらいます。")],
 ["このガチャ、どう使うの？","餃子を頼むと次回ドリンク無料クーポンを付けて"],
 "サービス品やクーポンの原価はお店の負担です。確率は、原価と当たる嬉しさのバランスで決めてください。",
 ["mobile-order","pos","reservation"],"")

feat("contact-form","shop","便","問い合わせフォーム＋お問い合わせ受信一覧",
 "サイトに問い合わせフォームを付けられます。届いた内容は受信先メールに届き、POSレジを使うタイプではPOS画面のお問い合わせ受信一覧でも見られます。",
 [("その場で送信できる","フォームはその場で送信されます。お客さんのメールアプリが立ち上がることはありません。受け付けは公開中のサイトだけです。"),
  ("メールと受信一覧へ","届いた内容は受信先メールアドレスに届きます。受信先が空欄なら、ログイン中のメールアドレスへ届きます。返信は届いたメールから行います。"),
  ("連絡先はAIに渡らない","AIが確認できるのは名前・件名・日時・未読かどうかまでです。メールアドレスと本文はAIに渡りません。")],
 [("フォームを付ける","AIに「お問い合わせフォームを付けて」と頼みます。"),
  ("受信先を設定する","設定で受信先メールアドレスを入れます（空欄ならログイン中のアドレスへ届きます）。"),
  ("メールと受信一覧で見る","届いた内容をメールで確認し、POSレジを使うタイプでは受信一覧でも確認します。")],
 ["お問い合わせフォームを付けて","問い合わせ来てる？"],
 "問い合わせ設定は全タイプで使えます。予約だけ型・サイトだけ型ではPOS画面への入口が出ないため、受信先メールで受け取る形です。AIが自動で知らせる仕組みはありません。",
 ["pos","agnostic-ai","reservation"],"")

feat("analytics","shop","析","売上集計とAI分析",
 "飲食型と予約会計型で使えます。集計は管理画面で今日／今週／今月を見られ、深い分析や改善提案はAIに聞けます。",
 [("管理画面で集計を見る","管理画面の「分析（売上・注文・予約）」で、売上・会計件数・客単価・予約・人気メニュー・日別売上・支払い方法を見られます。今週は直近7日です。"),
  ("AIに聞けば分析できる","「今週の売上を分析して」と聞けば、AIが集計を読んで答えます。時間帯の動きや前期間との比較も、AIに期間を指定して比べさせることができます（最大92日）。"),
  ("保存して見返す画面は準備中","AIに聞いた分析結果を保存して後から見返す専用画面は準備中です。集計と、AIに聞く分析は今すぐ使えます。")],
 [("お店の機能を使う","注文・会計・予約が入ると、集計で見られるようになります。"),
  ("管理画面で見る","今日／今週／今月を切り替えて確認します。"),
  ("AIに聞く","「今月の人気メニューは？」と聞くだけです。")],
 ["今週の売上を分析して","人気メニューを教えて","時間帯ごとの動きを見せて"],
 "AIの分析結果を保存して見返す画面は準備中です。集計にお客さんの名前や連絡先は含まれません。",
 ["pos","reservation","agnostic-ai"],"")

feat("qr-print","shop","QR","QRカード・商品一覧の印刷",
 "飲食型では席QRカードを印刷できます。商品一覧の印刷は飲食型と予約会計型で使えます。",
 [("QRカードのデザインを選べる","カードの大きさ、3つの色テーマ（シンプル白／夜の店ダーク／元気カラフル）、案内文、店名・席名の表示、QRの大きさを選べます。AIに「名刺サイズで黒地にして」と頼むこともできます。"),
  ("全席分を実寸で印刷","先に席を登録して保存し、用紙を選んで印刷画面を開くと、全席分が実寸で並びます。プリンター設定は「実際のサイズ（100%）」で印刷し、切り取り線で切って席に貼ります。1枚だけなら各席の「カードをコピー」で画像をコピーできます。"),
  ("商品一覧も印刷できる","商品一覧を写真付きで印刷・PDF保存できます。売り切れ・非表示も含まれるので、確認用に向いています。棚札用の小さい札レイアウトはありません。")],
 [("席を登録する","席の種類と数量を登録して保存します。"),
  ("デザインを決める","カードの大きさ・色テーマ・案内文などを決めます。"),
  ("印刷する","用紙を選んで印刷画面を開き、100%で印刷して切り取ります。")],
 ["QRカードを名刺サイズで黒地にして","商品一覧を印刷したい"],
 "",
 ["mobile-order","staff-order","menu-sheet"],"")

feat("industry-types","types","業","業種タイプ",
 "業種を選ぶと、要らない機能は出てきません。設定画面も、お客さんが見る受付画面も、タイプに合わせて変わります。問い合わせフォームは全タイプ共通です。",
 [("飲食型","飲食店向け。予約、席、モバイルオーダー、店員用オーダー、POSレジ、分析（売上・注文・予約）、当たり・ガチャ・クーポン。全部入りです。当たり・ガチャ・クーポンは使うものをONにします。"),
  ("予約会計型・指名なし","整体・鍼灸、動物病院、その他向け。予約、メニュー一覧、メニュー表印刷、POS会計、Square・Stripe決済、分析。席やモバイルオーダーは出しません。"),
  ("予約会計型・指名あり","美容室・理容室、ネイル、マツエク向け。予約会計型の機能に、担当スタッフの指名予約が加わります。"),
  ("予約だけ型／サイトだけ型","歯科・クリニック、士業・事務所向けは予約だけ。建設・工事などお店の機能が要らない方は、サイトだけ型で店舗機能そのものを出しません。どちらも問い合わせフォームは使えます。")],
 [("タイプを選ぶ","ライトは申し込み時に業種タイプを選び、そのタイプで固定です。スタンダード以上はサイトごとにタイプを選べて、後から変更もできます。"),
  ("要らない機能が消える","設定画面も受付画面も、タイプに合った機能だけになります。注文・予約の受付は、サイト公開とお店機能ONが必要です。")],
 ["うちは美容室だから指名ありにしたい","予約だけ使いたい"],
 "ライトの業種タイプは後から変更できません。使う機能に合ったタイプを選んでください。専用機能が必要な業種は、申し込み前に問い合わせで確認してください。",
 ["reservation","nomination","pos"],
 """<table>
<tr><th>タイプ</th><th>向いている業種</th><th>使える機能</th></tr>
<tr><td><b>飲食型</b></td><td>飲食店</td><td>予約、席、モバイルオーダー、店員用オーダー、POSレジ、分析（売上・注文・予約）、当たり・ガチャ・クーポン</td></tr>
<tr><td><b>予約会計型・指名なし</b></td><td>整体・鍼灸、動物病院、その他</td><td>予約、メニュー一覧、メニュー表印刷、POS会計、Square・Stripe決済、分析（売上・注文・予約）</td></tr>
<tr><td><b>予約会計型・指名あり</b></td><td>美容室・理容室、ネイル、マツエク</td><td>予約会計型＋担当スタッフの指名予約</td></tr>
<tr><td><b>予約だけ型</b></td><td>歯科・クリニック、士業・事務所</td><td>予約、問い合わせフォーム</td></tr>
<tr><td><b>サイトだけ型</b></td><td>建設・工事など、お店の機能が要らない方</td><td>サイト作成、問い合わせフォーム</td></tr>
</table>
<p class="note">問い合わせフォームは全タイプ共通です。</p>""")

feat("card-payment","pay","決","カード決済",
 "お店の対面はSquare、ネット販売やサブスクはStripe。飲食などの単発決済ならSquare、店舗でサブスクするならStripe、サイト上での販売もStripeが便利です。",
 [("お店の対面はSquare。カードは2.5%※","飲食などの対面の単発決済はSquareがおすすめです。POSレジのボタンから金額付きでSquare POSアプリへ飛んで決済し、終わるとPOSへ戻って会計済みになり、レシートも出ます。お店が用意するものはSquareアカウントと、レジ端末に入れたSquare POSアプリです。POSレジを開くブラウザとSquare POSアプリが同じスマホ・タブレットに入っていることが条件で、PCをレジにしている場合はこの形は使えません。お金はお店自身のSquareアカウントに直接入ります。"),
  ("お使いのスマホでタッチ決済。端末を用意しなくて大丈夫です","対応するスマホなら、Square POSアプリでタッチ決済を有効化するだけで、カードやモバイルウォレットをスマホにかざして受け付けられます。わざわざ決済端末を用意する必要がないのがおすすめです。※対応機種・OSや有効化の条件はSquareの定めによります。スマホのタッチ決済では電子マネー（交通系IC・iD・QUICPay）は受け付けられません。"),
  ("電子マネーや交通系カードも使えます※","Square Readerを使えば、交通系IC・iD・QUICPayなどの電子マネーやQRコード決済も受け付けられます。※電子マネーは、お店がご自身のSquareアカウント（Squareデータ）から有効化を申し込む形で、審査・有効化が終わるまでは受け付けられません。お客さん側の申請ではなく、当社が代わりに申し込むこともありません。対応範囲はSquare側の契約によります。"),
  ("ネット販売やサブスクはStripe","サイト上での販売や、店舗で使うサブスク（月額課金）は、Stripeを使うと簡単に仕組み化できます。Squareで対面以外の決済やサブスクをやる場合は、別途Square側での設定などが必要になります。現在のオンラインのカード決済は、席ごとにまとまった未会計注文から決済画面へ進む形で、手数料は成功した決済だけ3.6%です。初期費用も、決済分の月額固定費もかかりません。登録は管理画面からStripeの画面へ進み、本人確認と銀行口座登録を行います。お金はお店自身のStripeアカウントに直接入り、当社が売上を預かることはありません。"),
  ("おすすめの分け方","飲食などの単発決済利用ならSquare。店舗でサブスクするならStripe。サイト上で販売などもStripeが便利です。Squareの場合、店舗の対面以外は別途Square側での設定などが必要になります。"),
  ("これからは準備中","予約の事前決済、物販、コース契約、月額課金（サブスク）は、このシステムでは準備中です。Stripe側には仕組みがありますが、使えるようになるまでは出来るとは書きません。")],
 [("Squareアカウントとアプリを用意する","Squareアカウントを作り、レジに使うスマホ・タブレットにSquare POSアプリを入れて、お店のアカウントでログインします。電子マネーを使いたい場合は、ご自身のSquareアカウントから有効化も申し込みます。"),
  ("管理画面でSquareをオンにする","POSを開くブラウザと同じスマホ・タブレットで、Square決済をオンにします。"),
  ("POSのSquareボタンで会計する","席会計かレジ会計でSquareボタンを押すと、金額付きでSquare POSアプリへ飛びます。決済が終わるとPOSへ戻って会計済みになり、レシートも出ます。")],
 ["カード決済を付けたい","Squareの始め方を教えて"],
 "※ Squareの対面カード決済2.5%は、主要カードブランド（Visa・Mastercard・American Express・JCB・Diners Club・Discover）で、年間キャッシュレス決済額3,000万円未満かつ中小企業など、Squareの所定の条件を満たす場合です。それ以外は3.25%またはカスタム手数料です。電子マネー・QRコード決済は3.25%です。スマホのタッチ決済は対応機種・OSと有効化が条件で、電子マネーは受け付けられません。電子マネーはSquare Readerと、お店ご自身のSquareアカウントからの有効化申し込み・審査が必要です。Stripeのオンライン決済は3.6%です。料率は変わることがあります。",
 ["pos","pricing","reservation"],"")

feat("pricing","plan","料","料金との関係",
 "機能はプランで分けていません。主な違いはサイト数・ページ数・試作枠です。ライトは申し込み時に業種タイプを選び、そのタイプで固定です。",
 [("機能はプランで分けない","サイト作りも、お店の機能も、プランごとに使える・使えないを分けていません。表示されるお店機能は業種タイプに合わせて変わります。"),
  ("ライトは業種タイプ固定","ライトは申し込み時に業種タイプを選び、後から変更できません。スタンダード以上はサイトごとにタイプを選べて、後から変更もできます。"),
  ("初期費用0円・縛りなし","価格はすべて税別、初期費用0円・縛りなしです。"),
  ("AI課金は無料枠でほぼ足ります","接続はMCP不要のAI連携URL方式なので、無料枠のAIでもそのまま繋がります。日常のサイト更新は、無料枠の範囲で進められることがほとんどです。画像や動画を大量に作る場合は、有料プランが必要になることがあります。AIの利用料はお使いのAIサービスの料金がそのままかかり、このシステムがAI利用料を請求することはありません。その分、月額自体を抑えてあります。")],
 [("プランを選ぶ","作りたいサイト数とページ数で選びます。ライトを選ぶ場合は、使う機能に合った業種タイプも選びます。"),
  ("申し込む","申し込み画面からそのまま始められます。")],
 ["どのプランがいい？"],
 "独自ドメイン特典はアカウントに1つです。画像・動画の容量は1サイト300MB・転送月30GBまでで、上位プランはサイト数分を合算します。カード決済手数料など、使う機能によって別料金がかかるものがあります。",
 ["trial-my-library","custom-domain","agnostic-ai"],
 """<table class="plan">
<tr><th>プラン</th><th>月額（税別）</th><th>本番サイト数</th><th>全サイト合計ページ数（試作含む）</th><th>試作枠</th></tr>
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
"agnostic-ai": ('<div style="display:flex;gap:22px;align-items:center;justify-content:center;flex-wrap:wrap">'
  '<div style="background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 22px;box-shadow:var(--shadow);max-width:340px;text-align:left">'
  '<b style="display:block;margin-bottom:10px">AI-DXシステム（AI窓口）</b>'
  '<span style="display:block;color:var(--ink2);font-size:.92rem;margin-bottom:14px">☑ AI窓口をONにする</span>'
  '<span style="display:inline-block;background:var(--teal);color:#fff;font-weight:900;border-radius:999px;padding:8px 18px;margin:0 8px 8px 0">AI連携URLを発行</span>'
  '<span style="display:inline-block;background:#fff;color:var(--deep);border:1.5px solid var(--teal);font-weight:900;border-radius:999px;padding:7px 18px">AI連携URLをコピー</span></div>'
  '<div style="font-size:2rem;color:var(--teal);font-weight:900">→</div>'
  '<div class="chatbox" style="position:static;max-width:360px"><b>あなた</b>「AI連携URLをそのまま貼る」<br><b>AI</b>「説明書を読んで接続を確認しました。サイト一覧と進捗メモを読んで、現状を報告します」</div></div>',
  "管理画面で発行したAI連携URLを、お使いの対応AIへそのまま渡します"),
"base-library": ('<div class="shelf">'
  + "".join(f'<div class="book"><div class="cov" style="background:{c}">{n}</div><div class="bt">{n}<small>完成見本</small></div></div>'
            for n,c in [("PLASMA FESTIVAL 2027","#7c3aed"),("LUMIÈRE（ルミエール）","#0f766e"),("Clair（クレール）","#db2777"),("ひだまり珈琲","#b45309"),
                        ("株式会社あおい製作所","#155e75"),("そらいろマルシェ","#a21caf"),("ひかりクリニック","#0e7490"),("料亭旅館 月待庵","#166534")])
  + '</div>', "完成見本35件が並ぶ書庫。公開ページでは上から7件が開け、その下は契約後に開けます"),
"preview": (_browser("大きいプレビュー ― 美容室のサイト（下書き）",
   '<p class="sub" style="margin-bottom:12px"><b>PC／タブレット／スマホ</b>　場所指定　自由範囲指定　カラー　閉じる</p>'
   '<h4>髪に、やさしい時間を。</h4><p class="sub">完全予約制のプライベートサロン</p><span class="cta">予約する</span>'),
  "下書きの見た目を大きいプレビューで確認。会話はお使いのAIで行います"),
"range-select": ('<div class="rangewrap">' + _browser("大きいプレビュー ― カフェのサイト（下書き）",
   '<h4>季節のケーキ、はじめました。</h4><p class="sub">いちごのショートケーキ ¥680</p><span class="cta">メニューを見る</span>')
   + '<div class="rangetag">自由範囲指定</div><div class="rangerect"></div></div>',
  "場所指定で要素を指すか、自由範囲指定で囲んで、場所をAIに共有します"),
"color-palette": ('<div class="wheel"></div><div class="swatches">'
  + "".join(f'<i style="background:{c}"></i>' for c in ["#0f766e","#166534","#b45309","#c2410c","#db2777","#155e75"])
  + '</div>', "全体のテーマ色と、指した場所だけの色を試せます（試し表示だけ。閉じると元に戻ります）"),
"device-preview": ('<div class="devices">'
  '<div><div class="dev dev-pc"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">PC</div></div>'
  '<div><div class="dev dev-tab"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">タブレット（横長）</div></div>'
  '<div><div class="dev dev-phone"><div class="in"><b>カフェ みなも</b>季節のケーキ<span class="cta">予約する</span></div></div><div class="dev-label">スマホ</div></div></div>',
  "PC／タブレット／スマホを1つずつ切り替え、縦向き・横向きも変えて見られます"),
"publish-history": ('<div class="scr"><div class="scr-bar"><span>バージョン履歴</span><small>公開した時点の履歴</small></div><div class="scr-in">'
  '<div class="row"><span><b>2026/12/15 10:00</b>　6ページ</span><span class="badge">この版に戻す</span></div>'
  '<div class="row"><span><b>2026/12/14 15:30</b>　6ページ</span><span class="badge">この版に戻す</span></div>'
  '<div class="row"><span><b>2026/12/13 09:00</b>　5ページ</span><span class="badge">この版に戻す</span></div></div></div>',
  "戻すと下書きがその版に置き換わります。改めて公開すると反映されます"),
"trial-my-library": ('<div class="slots">'
  '<div class="slot"><span class="bdg">本番</span><b>カフェ みなも</b><p>公開用サイト</p></div>'
  '<div class="slot trial"><span class="bdg">試作（公開できません）</span><b>新しい案</b><p>本番とは別枠で試せます</p></div>'
  '<div class="slot"><span class="bdg" style="background:var(--tint);color:var(--deep)">MY書庫</span><b>去年のページ</b><p>移動して保管し、上限に数えません</p></div></div>',
  "試作は本番とは別枠。ページ数は本番と試作の合計で数えます"),
"custom-domain": ('<div class="scr"><div class="scr-bar"><span>独自ドメイン申し込み</span><small>アカウントに1つ</small></div><div class="scr-in">'
  '<div class="row"><span>希望する名前</span><span>your-shop</span></div>'
  '<div class="row"><span>候補ドメイン</span><span>your-shop.jp</span></div>'
  '<div class="row"><span><b>状態</b></span><span class="badge">申し込み受付済み（取得・設定中）</span></div></div></div>',
  "契約後にサイト設定から申し込み、運営が取得・設定します"),
"images": ('<div class="imggrid">'
  + "".join(f'<div class="im" style="background:{c}">{n}</div>' for n,c in
            [("A-1 店内","#0f766e"),("A-2 外観","#166534"),("A-3 メニュー","#b45309"),("A-4 スタッフ","#c2410c"),
             ("B-1 施術","#155e75"),("B-2 商品","#db2777"),("C-1 季節","#a21caf"),("C-2 店頭","#0e7490")])
  + '</div>', "フォルダに入れるとA-1のような番号が付きます。一覧と名前も一緒にAIへ"),
"videos": ('<div class="browser"><div class="mini" style="background:linear-gradient(135deg,#134e4a,#0f766e);color:#fff;text-align:center;padding:44px 22px">'
  '<div class="play">▶</div><h4 style="margin-top:16px;color:#fff">店内の様子（動画）</h4><p class="sub" style="color:#ccfbf1">サイト用 A-1</p></div></div>',
  "動画もフォルダと番号で管理。編集はAIが加工して保存します"),
"pdf": ('<div class="scr"><div class="scr-bar"><span>サイト用PDF一覧（資料）</span><small>＋ PDFを読み込む</small></div><div class="scr-in">'
  '<div class="row"><span><b>A-1</b>　会社案内.pdf</span><span>開く／URLをコピー</span></div>'
  '<div class="row"><span><b>A-2</b>　料金表.pdf</span><span>開く／URLをコピー</span></div>'
  '<div class="row"><span><b>3</b>　メニュー表.pdf</span><span>開く／URLをコピー</span></div></div></div>',
  "PDFはAIが資料として読み、ページ作りや商品登録に使えます"),
"nomination": ('<div class="scr"><div class="scr-bar"><span>予約フォーム</span><small>担当の指名</small></div><div class="scr-in">'
  '<div class="row"><span><b>日付・時間</b></span><span>10:00〜11:00</span></div>'
  '<div class="row"><span><b>人数</b></span><span>1名</span></div>'
  '<div class="row"><span><b>担当の指名</b></span><span>指名なし／山田／佐藤（この時間は埋まっています）</span></div></div></div>',
  "担当1人1枠1組。指名なしの1名予約は空いている担当に自動で割り当てられます"),
"menu-sheet": ('<div class="menutable"><h4>お品書き</h4>'
  '<p style="font-weight:900;color:var(--deep);margin:0 0 10px">一品料理</p>'
  '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;text-align:center">'
  '<div><div style="height:72px;border-radius:12px;background:#0f766e;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900">写真</div><b>刺身盛り合わせ</b><br>¥1,580</div>'
  '<div><div style="height:72px;border-radius:12px;background:#c2410c;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900">写真</div><b>焼き餃子</b><br>¥480</div>'
  '<div><div style="height:72px;border-radius:12px;background:#b45309;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900">見本絵</div><b>半チャーハン</b><br>¥520</div>'
  '</div></div>',
  "カテゴリごとに、写真・名前・価格が3列で並ぶ決まったレイアウトです"),
"gacha-coupon": ('<div class="grid2">'
  '<div class="card" style="text-align:center"><h3>当たり</h3><p><b>味玉サービス</b><br>0円で注文に入ります</p></div>'
  '<div class="card" style="text-align:center"><h3>クーポン</h3><p><b>次回ドリンク無料</b><br>画面を見せて使います</p></div></div>',
  "飲食型のモバイルオーダーで、来店や注文をきっかけに出せます"),
"contact-form": ('<div class="scr inbox"><div class="scr-bar"><span>お問い合わせ受信一覧</span><small>未読 1件</small></div><div class="scr-in">'
  '<div class="row unread"><span><b>山田様</b>　予約について</span><span class="badge">未読</span></div>'
  '<div class="row"><span><b>佐藤様</b>　営業時間について</span><span>既読</span></div></div></div>',
  "POSレジを使うタイプでは受信一覧でも見られます。メールにも届きます"),
"analytics": ('<div class="scr"><div class="scr-bar"><span>分析（売上・注文・予約）</span><small>今日／今週／今月</small></div><div class="scr-in">'
  '<div class="row"><span><b>売上</b></span><span class="amt">¥128,400</span></div>'
  '<div class="row"><span><b>人気メニュー</b>　刺身盛り合わせ</span><span>42件</span></div>'
  '<div class="row"><span><b>日別売上</b></span><span>横棒で表示</span></div>'
  '<div class="row"><span><b>支払い方法</b></span><span>現金／カード</span></div></div></div>',
  "管理画面で集計を見られ、時間帯や比較はAIに聞けます"),
"qr-print": ('<div class="qrcard"><b>あなたの店</b><div class="qr"></div><p style="font-weight:900;margin:0">カウンター1</p><p style="color:var(--ink2);font-size:.92rem">スマホで読み取って注文</p></div>',
  "席を登録し、大きさ・色テーマ・案内文を選んで全席分を印刷します"),
"card-payment": ('<div class="scr"><div class="scr-bar"><span>POSレジ・席会計</span><small>対面はSquare</small></div><div class="scr-in">'
  '<div class="row"><span><b>カウンター1</b>　未会計</span><span class="amt">¥2,540</span></div>'
  '<div class="row"><span>Square</span><span class="badge">対面で会計する</span></div>'
  '<div class="row"><span>カード決済（Stripe）</span><span class="badge">決済画面へ進む</span></div></div></div>',
  "お店の対面はSquareでカード2.5%※。ネット販売やサブスクはStripeが便利です"),
}

BY_SLUG = {f[0]: f for f in F}

def card(f):
    slug, ch, icon, title, lead = f[0], f[1], f[2], f[3], f[4]
    return (f'<a class="card" href="/builder/features/{slug}/"><div class="ic">{icon}</div>'
            f'<h3>{title}</h3><p>{lead}</p><div class="more">詳しく見る →</div></a>')

def render_index():
    out = [head("機能一覧", "じぶんでサイト作成の機能一覧。サイト作りも予約・POSレジ・モバイルオーダーも、機能はプランで分けていません。主な違いはサイト数・ページ数・試作枠です。", BASE + "/")]
    out.append("""<div class="hero center"><div class="wrap">
<div class="eyebrow">FEATURES</div>
<h1>機能は、全部入り。<br><span class="o">LIGHTプランから</span>思う存分。</h1>
<p class="lead">サイトを作る機能も、予約・POSレジ・モバイルオーダーといったお店の機能も、機能はプランで分けていません。主な違いはサイト数・ページ数・試作枠です。ライトは申し込み時に業種タイプを選び、そのタイプで固定です。ここでは、使える機能をひとつずつ説明します。</p>
<div class="pill-note">LIGHTから機能は全部入り。表示は業種タイプに合わせて。</div>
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


# Base一覧（dx-taro.com/base/）のヘッダーからBASE 09のカードまでを、そのまま取り込む。
# ページ自体がスクロールして見せる形（枠内スクロールではない）。長いが、そのまま見せる方が分かりやすい、という指示。
def base_embed_html():
    src_path = os.path.join(os.path.dirname(__file__), "..", "base", "index.html")
    with open(src_path, encoding="utf-8") as fh:
        src = fh.read()
    start = src.index('<main id="view-index">')
    cards_at = src.index('<div class="cards" id="cards">', start)
    head_part = src[start:cards_at]
    articles = re.findall(r'<article class="card".*?</article>', src[cards_at:], re.S)
    assert len(articles) >= 9, f"Baseカードが足りない: {len(articles)}"
    html_part = head_part + '<div class="cards" id="base-embed-cards">\n' + "\n".join(articles[:9]) + "\n</div></div>"
    # 見出しは機能ページ側のh1と重なるので、見た目はそのままにh1→divへ
    html_part = html_part.replace("<h1>", '<div class="idx-title">', 1).replace("</h1>", "</div>", 1)
    html_part = html_part.replace('<main id="view-index">', '<div class="base-embed">', 1)
    # 画像とBaseへのリンクは絶対パス／絶対URLに（testoでもそのまま開けるように）
    html_part = html_part.replace('src="assets/', 'src="https://dx-taro.com/base/assets/')
    html_part = html_part.replace('href="#/base/', 'href="https://dx-taro.com/base/#/base/')
    html_part = html_part.replace('href="ikioidou/"', 'href="https://dx-taro.com/base/ikioidou/"')
    # お問い合わせはmailtoを立ち上げず、その場の問い合わせフォームを開く
    html_part = re.sub(r'<a class="open-btn ghost contact" href="mailto:[^"]*">[^<]*</a>',
                       '<button type="button" class="open-btn ghost contact" data-contact-open>問い合わせする →</button>',
                       html_part)
    # 「詳しくはこちら」は、このページ下の「使い方」へスクロール
    html_part = html_part.replace('<button type="button" class="idx-more" data-scrollto="how-detail">詳しくはこちら ↓</button>',
                                  '<a class="idx-more" href="#base-library-detail">詳しくはこちら ↓</a>')
    html_part = html_part.replace('id="count-note"', 'id="base-embed-count"')
    script = """<script>(function(){
  var root=document.querySelector(".base-embed");if(!root)return;
  var chips=Array.prototype.slice.call(root.querySelectorAll(".chip[data-filter]"));
  var cards=Array.prototype.slice.call(root.querySelectorAll("#base-embed-cards .card"));
  var note=root.querySelector("#base-embed-count");
  chips.forEach(function(chip){chip.addEventListener("click",function(ev){
    ev.preventDefault();
    var f=chip.getAttribute("data-filter");
    chips.forEach(function(c){c.setAttribute("aria-pressed",c===chip?"true":"false");});
    var shown=0;
    cards.forEach(function(card){
      var ok=f==="all"||card.getAttribute("data-cat")===f;
      card.style.display=ok?"":"none";if(ok)shown++;
    });
    if(note)note.textContent="Base "+shown+"件を表示中（全35件） — 上から7件は開けます。その下は契約後に開けます";
  });});
})();</script>"""
    all_link = ('<div class="wrap base-all"><a class="btn primary" href="https://dx-taro.com/base/">'
                'Base一覧で全部見る（35件）→</a>'
                '<p class="vis-cap">ここではBase一覧のヘッダーからBASE 09までを載せていますが、全ての一覧はリンク先で確認できます。</p></div>')
    return html_part + all_link + "</div>" + script

# 部品カタログ（dx-taro.com/parts/）のヘッダーからP-06「スクロールで寄るズーム」までを、
# そのまま取り込む。Base書庫と同じく、ページ自体がスクロールして見せる形。
# CSSは .parts-embed へスコープし、JSはP-01〜P-06に必要な分だけ切り出して使う。
# data URI画像は重複排除して assets/parts-embed/ へ抽出する（HTMLを軽くするため）。
def _scope_parts_css(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        prelude = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == "{":
                depth += 1
            elif css[k] == "}":
                depth -= 1
            k += 1
        body = css[j + 1:k - 1]
        if prelude.startswith(("@media", "@supports")):
            out.append(prelude + "{" + _scope_parts_css(body) + "}")
        elif prelude.startswith("@"):
            out.append(prelude + "{" + body.strip() + "}")  # @keyframes はそのまま
        elif prelude:
            sels = []
            for sel in prelude.split(","):
                sel = sel.strip()
                if not sel or sel.startswith("html"):
                    continue  # html前提（スクロール挙動・コンソール埋め込み用）は持ち込まない
                if sel in (":root", "body"):
                    sels.append(".parts-embed")
                elif sel.startswith("body."):
                    sels.append(re.sub(r"^(body\.[\w-]+)\s+", r"\1 .parts-embed ", sel))
                elif sel == "main":
                    sels.append(".parts-embed .catalog-main")
                else:
                    sels.append(".parts-embed " + sel.replace("h1.title", ".title"))
            if sels:
                out.append(",".join(sels) + "{" + body.strip() + "}")
        i = k
    return "\n".join(out)

def parts_embed_html():
    src_path = os.path.join(os.path.dirname(__file__), "..", "parts", "index.html")
    with open(src_path, encoding="utf-8") as fh:
        src = fh.read()
    # --- CSS: 先頭〜P-06まで + hidden-part/動きを減らす設定/動画ポップアップ ---
    css_all = src[src.index("<style>") + len("<style>"):src.index("</style>")]
    css = css_all[:css_all.index("/* P-07 parallax */")]
    css += css_all[css_all.index(".hidden-part"):]
    scoped = _scope_parts_css(css)
    scoped += """
.parts-embed{overflow-x:clip;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding-bottom:44px}
.parts-embed .indexbar{top:78px;z-index:5}
.parts-embed .part{scroll-margin-top:88px}
.parts-embed .howto .tag{margin-left:0}
.parts-embed .parts-all{text-align:center;margin-top:36px}
@media(max-width:640px){.parts-embed .indexbar{top:67px}.parts-embed .part{scroll-margin-top:76px}.parts-embed header.top{padding-top:36px}}
"""
    # --- HTML: header.top 〜 P-06セクション終わりまで ---
    start = src.index('<header class="top">')
    p07 = src.rindex("<section", 0, src.index('id="p07"'))
    seg = src[start:p07]
    assert 'id="p06"' in seg and "スクロールで寄るズーム" in seg
    # 見出しは機能ページ側のh1と重なるので、見た目はそのままにh1→divへ
    seg = seg.replace('<h1 class="title serif">', '<div class="title serif">', 1)
    seg = seg.replace("</h1>", "</div>", 1)
    seg = seg.replace('<main class="wrap" id="catalog">', '<div class="wrap catalog-main">', 1)
    # 目次はP-01〜P-06だけ（P-07以降への死んだアンカーを残さない）
    seg = re.sub(r'\s*<a href="#p(?:0[7-9]|[12]\d|30)" data-jump="p(?:0[7-9]|[12]\d|30)">.*?</a>', "", seg)
    # 場面フィルタは、この範囲にある場面だけ
    seg = re.sub(r'\s*<button type="button" data-filter="(?:space|tape|enter)"[^>]*>[^<]*</button>', "", seg)
    # 動きを見る動画は公開URLで
    seg = seg.replace('data-video="assets/', 'data-video="https://dx-taro.com/parts/assets/')
    # data URI画像を重複排除してファイルへ抽出
    assets_dir = os.path.join(ROOT, "assets", "parts-embed")
    os.makedirs(assets_dir, exist_ok=True)
    used = set()
    def _img_repl(m):
        ext = "jpg" if m.group(1) == "jpeg" else m.group(1)
        raw = base64.b64decode(m.group(2))
        name = hashlib.sha256(raw).hexdigest()[:12] + "." + ext
        used.add(name)
        path = os.path.join(assets_dir, name)
        if not os.path.exists(path) or os.path.getsize(path) != len(raw):
            with open(path, "wb") as fh:
                fh.write(raw)
        return f'src="/builder/features/assets/parts-embed/{name}"'
    seg = re.sub(r'src="data:image/([a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=]+)"', _img_repl, seg)
    for name in os.listdir(assets_dir):
        if name not in used:
            os.remove(os.path.join(assets_dir, name))
    seg += "</div>"  # catalog-main を閉じる
    # --- 動きを見る動画モーダル ---
    vstart = src.index('<div class="vmodal"')
    vmodal = src[vstart:src.index("<script>", vstart)].strip()
    # --- JS: コピー/フィルタ/P-01/P-06/目次バー/P-03/P-05 + 動画モーダルだけ切り出す ---
    scripts = re.findall(r"<script>(.*?)</script>", src, re.S)
    main_js = next(s for s in scripts if "copy buttons" in s)
    def _slice(s, begin, end):
        return s[s.index(begin):s.index(end, s.index(begin))]
    js = 'var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;\n'
    js += _slice(main_js, "/* ---------- copy buttons", "/* ---------- tape duplication")
    js += _slice(main_js, "/* ---------- P-01 scrub hero", "/* ---------- P-06 scroll zoom")
    js += _slice(main_js, "/* ---------- P-06 scroll zoom", "        var plxFrame")
    js += _slice(main_js, "/* ---------- 目次バー", "/* ---------- P-03 course sequence")
    js += _slice(main_js, "/* ---------- P-03 course sequence", "/* ---------- P-12 falling")
    js = js.replace("document.querySelectorAll", "root.querySelectorAll")
    js = js.replace("updateScrub(); updateZoom(); updatePlx(); updateIndexbar();",
                    "updateScrub(); updateZoom(); updateIndexbar();")
    # 目次バーをしまう判定は、埋め込みヘッダーの下端を基準にする（上にヒーローがあるため）
    js = js.replace('var limit = topHeader ? topHeader.offsetHeight : 0;',
                    'var limit = topHeader ? topHeader.getBoundingClientRect().bottom + window.scrollY : 0;')
    vmodal_js = next(s for s in scripts if 'getElementById("vmodal")' in s)
    vjs = _slice(vmodal_js, "(function () {", "/* ---------- P-16 combo section")
    vjs = vjs.replace('document.querySelectorAll(".videobtn")', 'root.querySelectorAll(".videobtn")')
    vjs = vjs.replace("(function () {",
                      "(function () { var root=document.querySelector('.parts-embed'); if(!root) return;", 1)
    script = ("<script>(function(){\n  var root=document.querySelector(\".parts-embed\");if(!root)return;\n"
              + js + "\n})();\n" + vjs + "})();</script>")
    all_link = ('<div class="wrap parts-all"><a class="btn primary" href="https://dx-taro.com/parts/?v=20261226">'
                '部品カタログで全部見る（326件）→</a>'
                '<p class="vis-cap">ここでは部品カタログのヘッダーからP-06「スクロールで寄るズーム」までを'
                '載せていますが、全ての一覧はリンク先で確認できます。</p></div>')
    return ('<div class="parts-embed"><style>' + scoped + "</style>" + seg + all_link + vmodal
            + "</div>" + script)

# リード文の直下に入れる長文（slug -> html）
INTRO = {
"agnostic-ai": """<p class="lead" style="margin-top:18px">DX-taroの特色は、何と言ってもこれです。まずは言葉の成り立ちから。「agnostic（アグノスティック）」はギリシャ語に由来し、もとは「知らない・決めつけない」という意味の言葉です。システム開発の現場では、依存しないという意味でよく使われる言葉です。<br>DX-taroではこれをAIに置き換えて表現しております。</p>
<p class="lead" style="margin-top:18px">昨今のAIの進化は目を見張るものがあり、特に2026年のAIの進化は歴史に残る変化を遂げており、今後更なるスピードで進化することが考えられます。<br>DX-taroではこれらの事柄を踏まえ、システムはシステム、AIはAIとして切り離し、AIが進化したら、その分システムも即座に進化することができる体制を整えております。これがDX-taroがAGNOSTIC AIにこだわる理由です。</p>""",
}

def render_feature(f, idx):
    slug, ch, icon, title, lead, points, steps, say, note, related, extra = f
    label = CH[ch][1]
    url = f"{BASE}/{slug}/"
    out = [head(title, lead, url, orbitron=(slug == "agnostic-ai"), shippori=(slug == "parts"))]
    if slug == "agnostic-ai":
        h1 = ('<h1 class="agnostic-logo"><span class="silver">AGNOSTIC</span> '
              '<span class="ai">AI</span><span class="sub">（AI連携）</span></h1>')
    else:
        h1 = f"<h1>{title}</h1>"
    out.append(f"""<div class="hero"><div class="wrap">
<div class="crumbs"><a href="/builder/">紹介ページ</a> ／ <a href="/builder/features/">機能一覧</a> ／ {title}</div>
<div class="eyebrow">{label}</div>
{h1}
<p class="lead">{lead}</p>{INTRO.get(slug, "")}
</div></div>""")
    if slug == "base-library":
        out.append(base_embed_html())
    elif slug == "parts":
        out.append(parts_embed_html())
    elif slug in VISUAL:
        vhtml, vcap = VISUAL[slug]
        out.append(f'<section style="padding:44px 0 0"><div class="wrap"><div class="vis">{vhtml}'
                   f'<p class="vis-cap">{vcap}</p></div></div></section>')
    if extra:
        out.append(f'<section style="padding-bottom:0"><div class="wrap">{extra}</div></section>')
    detail_id = ' id="base-library-detail"' if slug == "base-library" else ""
    # Base書庫・部品カタログはカード側が使い方の説明になっているため、見出しを「使い方」にし、
    # 下の使い方3ステップは出さない（同じことの二重書きを避ける）
    points_heading = "使い方" if slug in ("base-library", "parts") else "できること"
    out.append(f'<section{detail_id}><div class="wrap"><div class="sec-head"><h2>{points_heading}</h2></div><div class="grid">')
    for h, p in points:
        out.append(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>')
    out.append("</div>")
    if note:
        out.append(f'<p class="note">{note}</p>')
    out.append("</div></section>")
    if slug in ("base-library", "parts"):
        if say:
            bubbles = "".join(f'<span class="bub">「{s}」</span>' for s in say)
            out.append('<section class="alt"><div class="wrap">'
                       f'<div class="say"><h3>AIへの言い方の例</h3>{bubbles}'
                       f'<p class="note">説明書はAI側が読み込むので、使い方を聞けばその場で答えてくれます。マニュアルを探す必要がありません。</p></div>')
            out.append("</div></section>")
    else:
        out.append('<section class="alt"><div class="wrap"><div class="sec-head"><h2>使い方</h2></div><div class="steps">')
        for i, (h, p) in enumerate(steps, 1):
            out.append(f'<div class="step"><span class="no">{i}</span><b>{h}</b><p>{p}</p></div>')
        out.append("</div>")
        if say:
            bubbles = "".join(f'<span class="bub">「{s}」</span>' for s in say)
            out.append(f'<div class="say" style="margin-top:26px"><h3>AIへの言い方の例</h3>{bubbles}'
                       f'<p class="note">説明書はAI側が読み込むので、使い方を聞けばその場で答えてくれます。マニュアルを探す必要がありません。</p></div>')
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
