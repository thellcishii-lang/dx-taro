#!/usr/bin/env python3
"""全国4シリーズ共通: 「今後の流れ」セクション＋ボタン類の形（testoで決まった形）。

生成器（build-maruhachi/curry/gyoza/kushiyaki.py）が生成したHTMLに
apply_future(html, series) を通すと、testo代表ページで決まった形になる。
既存ページへの一括反映にも同じ関数を使う（冪等）。
"""
import re
import urllib.parse

FUTURE_BLOCK = '<style>.dx-hand-underline{position:relative;padding-bottom:2px}.dx-hand-underline-svg{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}.dx-hand-underline-svg path{fill:none;stroke:#ee862a;stroke-width:2.5;stroke-linecap:round}\n/* 部品カタログ 文字の見せ方「◯囲み＋手書き注釈」(txt 10) の実装そのまま */\n@keyframes draw{to{stroke-dashoffset:0}}\n.bigword{font-family:"Hiragino Mincho ProN",serif;font-size:27px;font-weight:700;position:relative;padding:8px 18px}\n.bigword svg{position:absolute;inset:-6px;width:calc(100% + 12px);height:calc(100% + 12px);overflow:visible}.bigword ellipse{fill:none;stroke:#ee862a;stroke-width:3.5;stroke-dasharray:900;stroke-dashoffset:900;animation:draw 1.6s .3s forwards}\n.bigword ellipse{animation:draw 1.6s .25s ease-out forwards}\n.txt.v10 .note{position:absolute;right:8px;top:6px;transform:rotate(9deg);color:#ee862a;font-family:cursive;font-weight:900;font-size:32px;line-height:1.1;background:transparent;border:0;border-radius:0;box-shadow:none;padding:0;margin:0;white-space:nowrap}\n/* 見出し配置のための最小限の調整（部品の形・色・線・注釈は不変。複数行見出しが楕円に収まる余白だけ追加） */\n.dx-future .txt.v10{position:relative;display:inline-block;max-width:100%;margin:0 0 26px;padding-top:56px}\n.dx-future .bigword{display:inline-block;box-sizing:border-box;max-width:100%;line-height:1.4;margin:0;padding:32px 44px}\n.dx-future .dx-br-sp{display:none}.dx-future .dx-future-btn{opacity:0;transform:translateY(34px);transition:opacity .85s ease,transform .85s cubic-bezier(.2,.7,.25,1),box-shadow .25s ease}.dx-future .dx-future-btn.in{opacity:1;transform:none}@media(prefers-reduced-motion:reduce){.dx-future .dx-future-btn{opacity:1;transform:none;transition:none}}\n@media(max-width:820px){.dx-future .dx-br-sp{display:block}.dx-future .bigword{font-size:20px;padding:26px 30px}.dx-future .txt.v10 .note{font-size:27px;top:12px;right:4px}}\n/* 動きの順序: スクロールで見えたら、まず円をグルっと描き、その後「ココ大切！」が一文字ずつ書かれる */\n.dx-future .bigword ellipse{stroke-dasharray:100;stroke-dashoffset:100;animation:none}\n.dx-future .txt.v10.is-drawn .bigword ellipse{animation:draw 1.6s ease-in-out forwards}\n.dx-future .txt.v10 .note span{display:inline-block;opacity:0;clip-path:inset(-20% 100% -20% 0);transform:translateY(3px) rotate(-5deg);background:transparent;border:0;box-shadow:none;padding:0;margin:0}\n.dx-future .txt.v10.is-drawn .note span{animation:dx-note-write .3s ease-out forwards;animation-delay:calc(1.7s + var(--i)*.17s)}\n@keyframes dx-note-write{to{opacity:1;clip-path:inset(-20% -10% -20% 0);transform:translateY(0) rotate(0)}}\n@media(prefers-reduced-motion:reduce){.dx-future .bigword ellipse{stroke-dashoffset:0;animation:none}.dx-future .txt.v10 .note span{opacity:1;clip-path:none;transform:none;animation:none}}\n</style><section class="dx-future" style="background:#fff7eb;border-top:3px solid #f97316;padding:56px 20px 60px">\n<div style="max-width:880px;margin:0 auto;line-height:1.95;color:#1d2a1a">\n<p style="margin:0 0 10px;color:#e65100;font-weight:900;letter-spacing:.28em;font-size:12px">今後の流れ</p>\n<div class="txt v10"><h2 class="bigword">サイトは、作ったら<br class="dx-br-sp">終わりではなく、<br>広告として生きてくる時代へ。<svg viewBox="0 0 220 70" preserveAspectRatio="none" aria-hidden="true"><ellipse cx="110" cy="35" rx="104" ry="30" pathLength="100"/></svg></h2><div class="note" aria-label="ココ大切！"><span style="--i:0">コ</span><span style="--i:1">コ</span><span style="--i:2">大</span><span style="--i:3">切</span><span style="--i:4">！</span></div></div>\n<p style="margin:0 0 16px;font-size:16.5px">AIの進化でサイトが簡単に作れる時代になっていきます。そうなると、サイトは作ったら終わりのものではなく、<span class="dx-hand-underline">毎日更新して届ける<strong>広告</strong></span>として生きてくるものになってきます。これからの店舗経営でこれを早く理解するかしないかで大きく経営が変わってきます。</p>\n<p style="margin:0;font-size:16.5px"><span class="dx-hand-underline">だからこそ、早く気づいて動くことが大切です。</span>先に場所を取り、検索で見つかる形を育てていくことで<strong>SEOが盤石</strong>になり、広告枠としても高い価値が出てきます。また、このURLも同じような思考の元広げています。今後、広告枠としてさらに強化され、先着1店だけのこのページは、その流れにいち早く乗るための場所です。</p>\n<style>.dx-signup-bounce{display:inline-block;transition:transform .25s ease,box-shadow .25s ease}.dx-signup-bounce{--dx-shadow:rgba(60,45,20,.35)}.dx-signup-bounce:hover{animation:dx-biyon .55s cubic-bezier(.2,.8,.25,1.15);box-shadow:0 18px 36px var(--dx-shadow),0 3px 8px rgba(0,0,0,.18)}.btn-red.dx-signup-bounce{--dx-shadow:rgba(168,22,22,.45)}.dx-future .dx-signup-bounce[href*="signup"]{--dx-shadow:rgba(168,22,22,.45)}.dx-contact-open-btn.dx-signup-bounce{--dx-shadow:rgba(230,81,0,.16)}.dx-contact-open-btn.dx-signup-bounce:hover{box-shadow:0 8px 18px var(--dx-shadow),0 2px 5px rgba(0,0,0,.1)}.claim-btn2.dx-signup-bounce{--dx-shadow:rgba(8,38,20,.5)}.dx-links .b1.dx-signup-bounce{--dx-shadow:rgba(255,90,0,.5)}.dx-links .b2.dx-signup-bounce{--dx-shadow:rgba(0,0,0,.55)}.dx-links .b3.dx-signup-bounce{--dx-shadow:rgba(255,176,46,.45)}@keyframes dx-biyon{0%{transform:translateY(0) scale(1)}35%{transform:translateY(-7px) scale(1.045)}60%{transform:translateY(2px) scale(.985)}80%{transform:translateY(-3px) scale(1.02)}100%{transform:translateY(0) scale(1)}}@media(prefers-reduced-motion:reduce){.dx-signup-bounce:hover{animation:none}}</style>\n<style>\n.dx-meo-note{margin:28px 0 0;background:#fff;border:2px solid #f97316;border-radius:18px;padding:24px 26px;box-shadow:0 12px 30px rgba(230,81,0,.14);opacity:0;transform:translateY(34px);transition:opacity .85s ease,transform .85s cubic-bezier(.2,.7,.25,1)}\n.dx-meo-note.in{opacity:1;transform:none}\n.dx-meo-note p{margin:0;font-size:17px;line-height:2;font-weight:700;color:#1d2a1a}\n.dx-meo-note p.dx-meo-concierge{margin-top:14px;color:#e65100;font-weight:900}\n@media(max-width:640px){.dx-meo-note{padding:20px 18px;border-radius:14px}.dx-meo-note p{font-size:15.5px;line-height:1.95}}\n@media(prefers-reduced-motion:reduce){.dx-meo-note{opacity:1;transform:none;transition:none}}\n</style>\n<div class="dx-meo-note"><p>地域ページでは、現在、SEO対策とAIO対策しか出来てなく、実店舗として認識されないのに、これだけのSEOの力があります。このページで実店舗をやると、MEOの力が加わり、さらにSEOもAIOも効果を発揮します。</p><p class="dx-meo-concierge">SEO、MEO、AIO全てをAIコンシェルジュが導いてやってくれます！</p></div>\n<script>(function(){var el=document.querySelector(".dx-meo-note");if(!el)return;if(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches||!("IntersectionObserver" in window)){el.classList.add("in");return;}var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(el);el.classList.add("in");}});},{rootMargin:"0px 0px -12% 0px"});io.observe(el);})();</script>\n<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:36px">\n<a class="dx-signup-bounce dx-future-btn" href="{CLAIM_HREF}" style="box-sizing:border-box;flex:1 1 240px;display:inline-flex;align-items:center;justify-content:center;min-height:58px;padding:14px 24px;border:2px solid #d92323;border-radius:999px;background:#d92323;color:#fff;font-weight:900;font-size:17px;line-height:1.4;text-align:center;text-decoration:none;box-shadow:0 12px 28px rgba(168,22,22,.38),0 2px 6px rgba(0,0,0,.18)">申し込む</a>\n<button type="button" class="dx-contact-open-btn dx-signup-bounce dx-future-btn" data-contact-source="{SOURCE}" data-open-contact style="flex:1 1 240px;display:inline-flex;align-items:center;justify-content:center;min-height:58px;padding:14px 24px;border:2px solid #e65100;border-radius:999px;background:#fff;color:#e65100;font-weight:900;font-size:17px;line-height:1.4;text-align:center;cursor:pointer;box-shadow:0 6px 16px rgba(230,81,0,.16)">問い合わせする</button>\n</div>\n</div>\n</section>\n<script>(function(){\nvar head=document.querySelector(".dx-future .txt.v10");\nif(head){\n  var reducedHead=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;\n  if(reducedHead||!("IntersectionObserver" in window)){head.classList.add("is-drawn");}\n  else{\n    var ioHead=new IntersectionObserver(function(entries){entries.forEach(function(entry){\n      if(entry.isIntersecting){ioHead.unobserve(head);head.classList.add("is-drawn");}\n    });},{threshold:0.15});\n    ioHead.observe(head);\n  }\n}\nvar fbtns=[].slice.call(document.querySelectorAll(".dx-future .dx-future-btn"));\nfbtns.forEach(function(b,i){b.style.transitionDelay=(i*110)+"ms";});\nif(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches||!("IntersectionObserver" in window)){fbtns.forEach(function(b){b.classList.add("in");});}\nelse{var ioBtn=new IntersectionObserver(function(entries){entries.forEach(function(entry){if(entry.isIntersecting){ioBtn.unobserve(entry.target);entry.target.classList.add("in");}});},{rootMargin:"0px 0px -16% 0px"});fbtns.forEach(function(b){ioBtn.observe(b);});}\nvar els=[].slice.call(document.querySelectorAll(".dx-future .dx-hand-underline"));\nif(!els.length)return;\nvar NS="http://www.w3.org/2000/svg";\nvar reduced=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;\nfunction build(el,done){\n  var parent=el.parentElement; if(!parent)return;\n  if(getComputedStyle(parent).position==="static")parent.style.position="relative";\n  var old=parent.querySelector(":scope > .dx-hand-underline-svg[data-for=\'"+(el.dataset.dxUnderlineId||"")+"\']");\n  if(old)old.remove();\n  var pr=parent.getBoundingClientRect();\n  var range=document.createRange(); range.selectNodeContents(el);\n  var rects=[].slice.call(range.getClientRects()).filter(function(r){return r.width>8});\n  if(!rects.length)return;\n  var svg=document.createElementNS(NS,"svg");\n  svg.setAttribute("class","dx-hand-underline-svg"); svg.setAttribute("aria-hidden","true");\n  if(el.dataset.dxUnderlineId)svg.setAttribute("data-for",el.dataset.dxUnderlineId);\n  svg.style.width=pr.width+"px"; svg.style.height=pr.height+"px";\n  var total=rects.reduce(function(s,r){return s+r.width},0)||1; var elapsed=0;\n  rects.forEach(function(r){\n    var x1=r.left-pr.left, x2=r.right-pr.left, y=r.top-pr.top+r.height*0.90+2;\n    var segs=Math.max(1,Math.round((x2-x1)/72));\n    var d="M "+x1.toFixed(1)+" "+y.toFixed(1);\n    for(var i=1;i<=segs;i++){\n      var x=x1+(x2-x1)*i/segs, yy=y+((i%2)?-0.7:0.7); if(i===segs)yy=y;\n      var cx=x1+(x2-x1)*(i-0.5)/segs;\n      d+=" Q "+cx.toFixed(1)+" "+(y+((i%2)?0.9:-0.9)).toFixed(1)+" "+x.toFixed(1)+" "+yy.toFixed(1);\n    }\n    var path=document.createElementNS(NS,"path");\n    path.setAttribute("d",d); path.setAttribute("pathLength","100");\n    var dur=Math.max(0.18,1.7*(r.width/total));\n    path.style.strokeDasharray="100";\n    if(done||reduced){path.style.strokeDashoffset="0";}\n    else{path.style.strokeDashoffset="100";path.style.transition="stroke-dashoffset "+dur.toFixed(2)+"s linear "+elapsed.toFixed(2)+"s";}\n    elapsed+=dur; svg.appendChild(path);\n  });\n  parent.appendChild(svg);\n  if(!done&&!reduced){requestAnimationFrame(function(){requestAnimationFrame(function(){\n    svg.querySelectorAll("path").forEach(function(p){p.style.strokeDashoffset="0"});});});}\n}\nels.forEach(function(el,i){\n  el.dataset.dxUnderlineId="u"+i; var drawn=false;\n  function draw(){if(drawn)return;drawn=true;el.classList.add("is-drawn");build(el,false);}\n  if(reduced||!("IntersectionObserver" in window)){drawn=true;el.classList.add("is-drawn");build(el,true);}\n  else{var io=new IntersectionObserver(function(entries){entries.forEach(function(entry){\n    if(entry.isIntersecting){io.unobserve(el);setTimeout(draw,450)}});},{threshold:0.6});io.observe(el);}\n  var timer=null;\n  window.addEventListener("resize",function(){clearTimeout(timer);timer=setTimeout(function(){if(drawn)build(el,true)},150);});\n  if(document.fonts&&document.fonts.ready){document.fonts.ready.then(function(){if(drawn)build(el,true)});}\n});\n})();</script>'

HEADER_CSS = {'maruhachi': 'header.site{position:fixed;top:0;left:0;right:0;z-index:900;transition:transform .35s ease,opacity .35s ease}body.dx-hero-scrubbing header.site{transform:translateY(-110%);opacity:0;pointer-events:none}header .dx-header-contact.dx-contact-open-btn{background:#e65100;color:#fff;font-size:15px;padding:10px 18px}.dx-header-contact{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;border:2px solid #e65100;border-radius:999px;background:#e65100;color:#fff;font-weight:900;font-size:15px;line-height:1.4;white-space:nowrap;cursor:pointer;box-shadow:0 4px 14px rgba(230,81,0,.18)}main section[id]{scroll-margin-top:100px}.noren{max-width:none;padding-right:10px}@media(max-width:860px){nav.main{display:none}.noren{flex-wrap:nowrap;padding:8px 10px;gap:8px}.mark{width:36px;height:36px;font-size:20px;flex:none}.noren>div:nth-child(2){min-width:0;flex:1 1 auto}.name{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:-.04em}.sub{font-size:10.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}header .dx-header-contact.dx-contact-open-btn{flex:none;margin-left:auto;min-height:40px;padding:8px 13px!important;font-size:13.5px!important}}@media(max-width:640px){a.dx-signup-bounce,button.dx-signup-bounce{font-size:15px!important;padding-left:14px!important;padding-right:14px!important}}', 'curry': 'header.site{position:fixed;top:0;left:0;right:0;z-index:900;transition:transform .35s ease,opacity .35s ease}body.dx-hero-scrubbing header.site{transform:translateY(-110%);opacity:0;pointer-events:none}header .dx-header-contact.dx-contact-open-btn{background:#e65100;color:#fff;font-size:15px;padding:10px 18px}.dx-header-contact{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;border:2px solid #e65100;border-radius:999px;background:#e65100;color:#fff;font-weight:900;font-size:15px;line-height:1.4;white-space:nowrap;cursor:pointer;box-shadow:0 4px 14px rgba(230,81,0,.18)}main section[id]{scroll-margin-top:100px}.noren{max-width:none;padding-right:10px}@media(max-width:860px){nav.main{display:none}.noren{flex-wrap:nowrap;padding:8px 10px;gap:8px}.mark{width:36px;height:36px;font-size:20px;flex:none}.noren>div:nth-child(2){min-width:0;flex:1 1 auto}.name{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:-.04em}.sub{font-size:10.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}header .dx-header-contact.dx-contact-open-btn{flex:none;margin-left:auto;min-height:40px;padding:8px 13px!important;font-size:13.5px!important}}@media(max-width:640px){a.dx-signup-bounce,button.dx-signup-bounce{font-size:15px!important;padding-left:14px!important;padding-right:14px!important}}', 'kushiyaki': 'header{transition:transform .35s ease,opacity .35s ease;background:rgba(23,16,8,.94);mix-blend-mode:normal;gap:12px}body.dx-hero-scrubbing header{transform:translateY(-110%);opacity:0;pointer-events:none}header .dx-header-contact.dx-contact-open-btn{background:#e65100;color:#fff;font-size:15px;padding:10px 18px}.dx-header-contact{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;border:2px solid #e65100;border-radius:999px;background:#e65100;color:#fff;font-weight:900;font-size:15px;line-height:1.4;white-space:nowrap;cursor:pointer;box-shadow:0 4px 14px rgba(230,81,0,.18)}section[id]{scroll-margin-top:96px}header{padding-right:10px}@media(max-width:860px){header nav{display:none}header{padding:12px;gap:10px}.logo{font-size:15.5px;letter-spacing:.02em;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}header .dx-header-contact.dx-contact-open-btn{flex:none;margin-left:auto;min-height:40px;padding:8px 13px!important;font-size:13.5px!important}}@media(max-width:640px){a.dx-signup-bounce,button.dx-signup-bounce{font-size:15px!important;padding-left:14px!important;padding-right:14px!important}}', 'gyoza': 'header .btn[data-open-contact]{background:#e65100;color:#fff;border-color:#e65100}header .dx-header-contact.dx-contact-open-btn{background:#e65100;color:#fff;font-size:15px;padding:10px 18px}.dx-header-contact{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 18px;border:2px solid #e65100;border-radius:999px;background:#e65100;color:#fff;font-weight:900;font-size:15px;line-height:1.4;white-space:nowrap;cursor:pointer;box-shadow:0 4px 14px rgba(230,81,0,.18)}@media(max-width:860px){.hd{padding:10px 12px;gap:10px}.logo{font-size:15px;min-width:0;overflow:hidden;text-overflow:ellipsis}header .btn[data-open-contact],header .dx-header-contact.dx-contact-open-btn{flex:none;margin-left:auto;padding:8px 13px!important;font-size:13.5px!important}}@media(max-width:640px){a.dx-signup-bounce,button.dx-signup-bounce{font-size:15px!important;padding-left:14px!important;padding-right:14px!important}}'}

# 「このURLで申し込む」「ビジネス視点」ボタンの影（背景・ボタン色に合わせる）
CLAIM_SHADOW = {
    "maruhachi": ("", ""),
    "curry": ("", "--dx-shadow:rgba(94,48,6,.5)"),
    "gyoza": ("--dx-shadow:rgba(255,90,0,.45)", "--dx-shadow:rgba(94,48,6,.5)"),
    "kushiyaki": ("--dx-shadow:rgba(255,90,0,.45)", "--dx-shadow:rgba(94,48,6,.5)"),
}

STORE_NAME = {
    "maruhachi": "八百屋まる八",
    "gyoza": "世界の餃子",
    "kushiyaki": "世界の串焼き",
    "curry": "お母さんのライスカレー",
}


def _claim_href(html, series):
    m = re.search(r'href="(https://dx-taro\.web\.app/signup\?claim=[^"]+)"', html)
    if m:
        return m.group(1)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    if m:
        return "https://dx-taro.web.app/signup?claim=" + urllib.parse.quote(m.group(1), safe="")
    return "https://dx-taro.web.app/signup"


def _add_class(tag, cls):
    if cls in tag:
        return tag
    if 'class="' in tag:
        return tag.replace('class="', 'class="' + cls + " ", 1)
    return tag[:-1] + ' class="' + cls + '">'


def _bounce_buttons(html, series):
    """指定ボタン全部にビヨン（dx-signup-bounce）を付け、申込み系2ボタンの幅を揃える。"""
    claim_shadow, biz_shadow = CLAIM_SHADOW.get(series, ("", ""))

    def claim_repl(m):
        tag = _add_class(m.group(1), "dx-signup-bounce")
        style = "width:min(100%,440px);white-space:nowrap;text-align:center;box-sizing:border-box"
        if claim_shadow:
            style += ";" + claim_shadow
        if 'style="' in tag:
            tag = re.sub(r'style="[^"]*"', 'style="' + style + '"', tag, count=1)
        else:
            tag = tag[:-1] + ' style="' + style + '">'
        return tag + m.group(2)

    html = re.sub(r'(<a [^>]*>)(このURLで申し込む)', claim_repl, html)

    def biz_repl(m):
        tag = _add_class(m.group(1), "dx-signup-bounce")
        style = "width:min(100%,440px);white-space:nowrap;text-align:center;box-sizing:border-box"
        if biz_shadow:
            style += ";" + biz_shadow
        if 'style="' in tag:
            tag = re.sub(r'style="[^"]*"', 'style="' + style + '"', tag, count=1)
        else:
            tag = tag[:-1] + ' style="' + style + '">'
        return tag + m.group(2)

    html = re.sub(r'(<a [^>]*>)(ビジネス視点での考え方はこちら)', biz_repl, html)

    # フッター案内帯 b1/b2/b3
    for b in ("b1", "b2", "b3"):
        html = html.replace('class="%s"' % b, 'class="%s dx-signup-bounce"' % b)
    # 詳しくは じぶんでサイト作成のページで / DX-taro じぶんでサイト作成で作ってみる
    def detail_repl(m):
        tag = _add_class(m.group(1), "dx-signup-bounce")
        if "--dx-shadow" not in tag:
            if 'style="' in tag:
                tag = tag.replace('style="', 'style="--dx-shadow:rgba(255,90,0,.45);', 1)
            else:
                tag = tag[:-1] + ' style="--dx-shadow:rgba(255,90,0,.45)">'
        return tag + m.group(2)
    html = re.sub(r'(<a [^>]*>)((?:詳しくは|DX-taro じぶんでサイト作成で作ってみる)[^<]*)', detail_repl, html)
    return html


def _header(html, series):
    """ヒーロー超えたらヘッダーが出る形＋ヘッダー内にオレンジ地・白文字の問い合わせボタン。"""
    css = HEADER_CSS.get(series, "")
    if css and "dx-header-contact" not in html.split("</head>")[0]:
        html = html.replace("</head>", "<style>" + css + "</style></head>", 1)
    if series == "gyoza":
        # 餃子は既にその形（ヘッダー内ボタン＋スクロールで出る）。色だけオレンジに揃え、ビヨンを付ける
        header_seg = re.search(r'<header.*?</header>', html, flags=re.S)
        if header_seg and "data-open-contact" in header_seg.group(0):
            html = re.sub(r'<button class="btn" data-open-contact>問い合わせする</button>',
                          '<button class="btn dx-signup-bounce" data-open-contact>問い合わせする</button>', html, count=1)
            return html
        # トップ・都道府県・ビジネス視点などヘッダーにボタンが無いページには足す
        btn = ('<button type="button" class="dx-header-contact dx-contact-open-btn dx-signup-bounce" '
               'data-contact-source="gyoza" data-open-contact>問い合わせする</button>')
        m = re.search(r'</header>', html)
        if m:
            before = html[:m.start()]
            if before.rstrip().endswith("</div>"):
                idx = before.rfind("</div>")
                html = html[:idx] + btn + html[idx:]
            else:
                html = html[:m.start()] + btn + html[m.start():]
        return html
    if "dx-header-contact" in html.split("</header>")[0].split("<header")[-1]:
        return html
    btn = ('<button type="button" class="dx-header-contact dx-contact-open-btn dx-signup-bounce" '
           'data-contact-source="%s" data-open-contact>問い合わせする</button>' % series)
    # ヘッダーの閉じタグ直前（内側divがある場合はその中）に入れる
    m = re.search(r'</header>', html)
    if not m:
        return html
    before = html[:m.start()]
    if before.rstrip().endswith("</div>"):
        idx = before.rfind("</div>")
        html = html[:idx] + btn + html[idx:]
    else:
        html = html[:m.start()] + btn + html[m.start():]
    # bodyに初期クラス（ヒーロー内では隠す）と判定JS
    if 'class="dx-hero-scrubbing"' not in html:
        html = re.sub(r'<body(\s[^>]*)?>', lambda mm: '<body class="dx-hero-scrubbing">' if not mm.group(1) else mm.group(0).replace('class="', 'class="dx-hero-scrubbing ', 1) if 'class="' in mm.group(0) else mm.group(0)[:-1] + ' class="dx-hero-scrubbing">', html, count=1)
    hero_sel = ".hero" if series == "kushiyaki" else "#scrub"
    js = ("<script>(function(){var hero=document.querySelector('%s');if(!hero){document.body.classList.remove('dx-hero-scrubbing');return;}"
          "function render(){document.body.classList.toggle('dx-hero-scrubbing',hero.getBoundingClientRect().bottom>120);}"
          "var ticking=false;function queue(){if(!ticking){ticking=true;requestAnimationFrame(function(){render();ticking=false;});}}"
          "addEventListener('scroll',queue,{passive:true});addEventListener('resize',queue);render();})();</script>" % hero_sel)
    if "dx-hero-scrubbing',hero" not in html:
        html = html.replace("</body>", js + "</body>", 1)
    return html


def _curry(html):
    """カレー: お店問い合わせセクション無し。アクセスを消して、そこに問い合わせボタン。"""
    if 'id="access"' in html:
        inquiry = ('<section id="inquiry" style="text-align:center">'
                   '<button type="button" class="dx-contact-open-btn dx-signup-bounce" data-contact-source="curry" data-open-contact '
                   'style="display:inline-flex;align-items:center;justify-content:center;width:min(340px,100%);min-height:58px;padding:14px 24px;border:none;border-radius:999px;background:#e65100;color:#fff;font-weight:900;font-size:17px;line-height:1.4;text-align:center;cursor:pointer;box-sizing:border-box">問い合わせする</button>'
                   '</section>')
        html = re.sub(r'<section id="access">.*?</section>', inquiry, html, count=1, flags=re.S)
    if 'id="contact"' in html:
        html = re.sub(r'<section id="contact">.*?</section>', '', html, count=1, flags=re.S)
    html = html.replace('<a href="#access">アクセス</a>', '')
    html = html.replace('<a href="#contact">お問い合わせ</a>', '')
    # 問い合わせモーダルが無いページ（市町村ページ）にはモーダル一式を足す
    if "dxContactModal" not in html:
        modal = ('<link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b">'
                 '<div class="dx-contact-modal" id="dxContactModal" data-contact-source="curry" data-contact-store="お母さんのライスカレー" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">ルー・物販・このページの引き継ぎのご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>ルー・物販について</option><option>店舗・営業について</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="curry" data-close-contact>閉じる</button></div></div></div>'
                 '<script src="/assets/contact-modal.js?v=20261226b"></script>')
        html = html.replace("</body>", modal + "</body>", 1)
    return html


def apply_future(html, series):
    if "dx-future" in html:
        return html
    if series == "curry":
        html = _curry(html)
    html = _header(html, series)
    html = _bounce_buttons(html, series)
    block = FUTURE_BLOCK.replace("{CLAIM_HREF}", _claim_href(html, series)).replace("{SOURCE}", series)
    # フッター案内帯（dx-madewith）の前、無ければフッターの前に入れる
    for marker in ('<p class="dx-madewith"', '<footer'):
        idx = html.find(marker)
        if idx >= 0:
            return html[:idx] + block + html[idx:]
    return html.replace("</body>", block + "</body>", 1)
