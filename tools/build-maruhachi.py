#!/usr/bin/env python3
"""八百屋まる八 全国市町村店ページ生成（全部スクラブ版）。

tools/municipalities.csv の全市町村について
maruhachi/<pref-slug>/<city-slug>/index.html を生成し、
maruhachi/index.html（都道府県一覧）、maruhachi/<pref-slug>/index.html、
sitemap.xml の maruhachi エントリを更新する。
共有CSS/JSは maruhachi/assets/、画像は /base/assets/ を共用する。
"""
import csv
import hashlib
import html
import os
import re
import sys
import urllib.parse
from collections import OrderedDict
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_common
import future_common

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "tools", "municipalities.csv")
OUT = os.path.join(ROOT, "maruhachi")
SITE = "https://dx-taro.com"
GTM = "GTM-MV2Q72HJ"

# 地方ごとの地場産品（本文の地域差）
REGION_PRODUCE = {
    "北海道": [("じゃがいも", "男爵とキタアカリ。ほくほく感が違います"), ("玉ねぎ", "北見の大地で育った甘い玉ねぎ"), ("とうもろこし", "糖度の高さは北の大地の自慢"), ("にんじん", "色の濃い、甘みにんじん")],
    "東北": [("りんご", "蜜の入った食べごろを選びます"), ("ねぎ", "鍋の季節に欠かせない太ねぎ"), ("白菜", "霜に当たって甘くなった白菜"), ("さくらんぼ", "初夏の宝石。時期が来たら即並びます")],
    "関東": [("葉付き大根", "朝掘り。葉までおいしい"), ("ほうれん草", "根元の赤い甘いやつ"), ("ねぎ", "焼いても鍋でも主役級"), ("小松菜", "シャキッと新鮮な地場もの")],
    "中部": [("白菜", "鍋に、漬物に。冬の主役"), ("りんご", "高原の寒暖差が甘さを育てます"), ("レタス", "朝採りのシャキシャキ感"), ("みかん", "太陽を浴びた甘酸っぱさ")],
    "近畿": [("九条ねぎ", "香りの良さは別格です"), ("水菜", "鍋にもサラダにも"), ("みかん", "有田の太陽が詰まってます"), ("たけのこ", "春の知らせ。掘りたてが命")],
    "中国": [("レモン", "瀬戸内の香り高いレモン"), ("白菜", "甘みのある冬白菜"), ("ねぎ", "薬味から鍋まで万能"), ("ぶどう", "大粒で甘い、贈答にも")],
    "四国": [("温州みかん", "小玉で甘い。当たりのロット"), ("なす", "艶々。揚げ浸し日和"), ("ゆず", "香りが立つ、冬の名脇役"), ("さつまいも", "ねっとり甘い鳴門の味")],
    "九州・沖縄": [("温州みかん", "甘さ濃厚、冬の定番"), ("さつまいも", "紅はるかの甘さは格別"), ("ゴーヤー", "苦みがクセになる南の味"), ("マンゴー", "夏の贈答の王様")],
}
# 特売カード（画像はBase資産を共用）
DEALS = [
    ("完熟トマト", "樹で赤くなってから採った本物の完熟。皮が薄くて、かじると甘みが広がります。", "f9b681d25bfb4072.jpg", "真っ赤に熟したトマトの山", 380, "4個入り"),
    ("春キャベツ", "巻きがふんわり、葉がやわらかい今だけの味。生で千切りが一番です。", "696cff01db3d2ace.jpg", "ずっしり重い春キャベツ", 250, "1玉"),
    ("いちご「とちあいか」", "酸味が少なくて甘さが濃い。お子さんのおやつに、そのままどうぞ。", "d3181ffc082c9e69.jpg", "艶のある真っ赤ないちご", 680, "1パック"),
    ("店先の旬野菜セット", "今朝市場で選んだ旬を詰め合わせ。迷ったらこれで間違いなし。", "3bd6b0a02062d0c6.jpg", "色とりどりの野菜が並ぶ店先", 1280, "1セット"),
]
LEADS = [
    "毎朝5時、市場で自分の目で見て、手で触って選んだ野菜と果物だけを並べています。{city}の食卓に、今朝の旬を届けます。",
    "{city}で暮らす人の台所を支える八百屋です。仕入れは毎朝、目利きの手で一つずつ確かめてから。",
    "値札は店主の手書き。今朝の仕入れが、そのまま今日の品揃えです。{city}の今日の食卓は、ここから始まります。",
    "野菜は鮮度が命。{short}店の棚は、朝の市場で決まります。今日いちばん旨いものだけを、今日の値段で。",
    "「今日は何が旨い？」と聞かれたら、店主が即答します。{city}の食卓の相談相手、それがまる八です。",
    "スーパーでは並ばない、地場の旬と訳ありの掘り出し物。{city}で八百屋を探すなら、まず店先を覗いてください。",
]
LOCAL_TEXT = [
    "{pref}{city}の季節は、店先の顔ぶれで分かります。地場のものは地場で。{produce}をはじめ、その時期いちばん旨いものを並べます。",
    "{city}のまわりで育った野菜は、鮮度が違います。{produce}など、{region}の恵みを中心に、旬の移ろいを店先でお伝えします。",
    "遠くから運ぶより、近くで採れたものを。{pref}{short}店では{produce}といった地元の味を大切にしています。",
    "{city}の台所は、季節で献立が決まります。{produce}の時期は短いからこそ、店先に出たら即お知らせします。",
    "畑から店先までが短いのが地場の強み。{pref}の{produce}は、採れたての香りがそのまま残っています。",
]
# 全国共通の品揃えプール（市町村ごとに決定的に選び、並びと顔ぶれを変える）
COMMON_ITEMS = [
    ("完熟トマト", "皮の薄さと甘さで選んだ本物の完熟", "4個入り", 380),
    ("葉付き大根", "葉までおいしい朝掘り。葉は味噌汁に", "1本", 180),
    ("きゅうり", "いぼが立って、張りのあるものだけ", "3本入り", 220),
    ("なす", "艶と重さで選ぶ。揚げても焼いても", "3本入り", 260),
    ("ピーマン", "肉厚で、苦みがやわらかい", "1袋", 180),
    ("キャベツ", "ずっしり重いものが甘い証拠", "1玉", 250),
    ("玉ねぎ", "吊るして乾かした、甘みの強い玉", "1袋", 280),
    ("じゃがいも", "煮崩れしにくいものと、ほくほくのもの", "1袋", 320),
    ("にんじん", "色の濃い、甘みにんじん", "3本入り", 200),
    ("長ねぎ", "白い部分が長く、張りのある太ねぎ", "1束", 220),
    ("ほうれん草", "根元の赤い、甘いほうれん草", "1束", 180),
    ("小松菜", "シャキッと新鮮。炒め物に", "1束", 160),
    ("ブロッコリー", "蕾がぎゅっと締まったもの", "1株", 240),
    ("白菜", "霜に当たって甘くなった冬白菜", "1/2玉", 280),
    ("里芋", "ねっとり、煮物がごちそうになる", "1袋", 340),
    ("さつまいも", "蜜の出る、甘いさつまいも", "1袋", 360),
    ("れんこん", "節が太く、穴の小さいもの", "1節", 300),
    ("ごぼう", "香りの強い、土付きごぼう", "1束", 240),
    ("かぼちゃ", "粉質でほくほく。煮物にもサラダにも", "1/4個", 260),
    ("とうもろこし", "朝採りの甘さは別格", "2本入り", 380),
    ("枝豆", "実入りが良く、香りの立つ枝豆", "1袋", 340),
    ("そら豆", "初夏だけの贅沢。塩ゆでで", "1袋", 420),
    ("アスパラガス", "穂先が締まって、まっすぐなもの", "1束", 320),
    ("みかん", "小玉で甘い。当たりのロット", "1袋", 480),
    ("りんご", "蜜の入った食べごろを選びます", "2個入り", 420),
    ("梨", "果汁たっぷり、シャリッと甘い", "2個入り", 520),
    ("柿", "種なしで、甘さの濃い柿", "3個入り", 480),
    ("ぶどう", "大粒で甘い。贈答にも", "1房", 880),
    ("桃", "香りが立ってきた食べごろ", "2個入り", 680),
    ("いちご", "酸味が少なく、甘さが濃い", "1パック", 680),
    ("バナナ", "房の張りで選ぶ、食べごろバナナ", "1房", 280),
    ("レモン", "香り高く、果汁の多いレモン", "3個入り", 300),
    ("卵", "黄身の色が濃い、朝の食卓の定番", "10個入り", 320),
    ("豆腐・厚揚げ", "地元の豆腐屋から毎朝届きます", "1丁", 180),
    ("漬物", "店主が漬けた、その時期の漬物", "1パック", 300),
    ("干し芋", "ねっとり甘い、おやつの王様", "1袋", 520),
]
# 旬のカレンダー（季節ごと）
SEASONS = [
    ("春", "芽吹きの季節", ["たけのこ", "春キャベツ", "新玉ねぎ", "そら豆", "アスパラガス", "いちご"]),
    ("夏", "太陽の季節", ["とうもろこし", "枝豆", "完熟トマト", "なす", "きゅうり", "桃"]),
    ("秋", "実りの季節", ["さつまいも", "里芋", "柿", "梨", "ぶどう", "れんこん"]),
    ("冬", "甘みが増す季節", ["白菜", "大根", "長ねぎ", "みかん", "ほうれん草", "かぼちゃ"]),
]
# 選び方・保存のコツ
TIPS = [
    ("トマトの選び方", "お尻の星印がはっきり出ていて、ずっしり重いもの。冷やしすぎると甘さがぼけるので、食べる少し前に冷やすのがコツです。"),
    ("葉物の保存", "濡らした新聞紙かキッチンペーパーで包んで立てて冷蔵庫へ。根元を少し切って水に浸けると、しおれた葉も戻ります。"),
    ("玉ねぎとじゃがいも", "一緒に置くと傷みが早くなります。風通しのいい暗い所に、別々に置くのが長持ちの秘訣です。"),
    ("きゅうりの見分け方", "いぼが痛いくらい立っていて、太さが均一なもの。曲がっていても味は同じ。安い日は漬物用にまとめ買いを。"),
    ("果物の食べごろ", "香りが立ってきたら食べごろの合図。桃と梨は冷やしすぎ厳禁、食べる2時間前に冷蔵庫へ。"),
    ("ねぎの甘さ", "白い部分が長くて張りのあるものほど甘い。焼いて塩だけで、立派な一品になります。"),
    ("キャベツの重さ", "同じ大きさなら重い方が中身が詰まって甘い。芯をくり抜いて濡らしたペーパーを詰めると長持ちします。"),
    ("大根は葉まで", "葉は味噌汁や炒め物に。実は上半分が甘くてサラダ向き、下半分は辛みがあって薬味向きです。"),
]
# 今夜の献立（組み合わせ）
MENUS = [
    ("完熟トマトと卵の炒め物", "小松菜の味噌汁", "きゅうりの浅漬け"),
    ("なすの揚げ浸し", "ほうれん草のおひたし", "大根と油揚げの味噌汁"),
    ("キャベツと豚肉の蒸し煮", "にんじんのきんぴら", "ねぎたっぷりの味噌汁"),
    ("里芋の煮っころがし", "ブロッコリーの胡麻和え", "白菜の浅漬け"),
    ("とうもろこしご飯", "枝豆の塩ゆで", "トマトの冷やし鉢"),
    ("かぼちゃの煮物", "ごぼうとれんこんのきんぴら", "ほうれん草の味噌汁"),
    ("長ねぎの焼き浸し", "さつまいもの甘煮", "小松菜と厚揚げの煮物"),
    ("白菜と豚バラのミルフィーユ鍋", "大根おろし", "みかんで締めのデザート"),
]
# 店主の約束（言い回しのバリエーション）
PROMISES = [
    ("目で見て、手で触って選ぶ", "市場では一つずつ手に取って確かめます。自分の台所に並べたいものだけを、店先に並べます。"),
    ("地場のものは、地場で", "近くで採れた野菜は鮮度が違います。{city}のまわりの畑の味を、まず店先に置きます。"),
    ("値札は店主の手書き", "その日の仕入れで値段は変わります。安く仕入れた日は、安く売る。それが八百屋です。"),
    ("売り切れたら、ごめんなさい", "鮮度を落としてまで並べません。その代わり、翌朝また市場で一番いいものを選んできます。"),
    ("食べ方まで、声をかける", "「今日のトマトは冷やしすぎないで」そんな一言も一緒に売っています。迷ったら聞いてください。"),
    ("まとめ買いに、応えます", "漬物用、鍋用、贈答用。量が多い日は声をかけてください。市場で多めに仕入れてきます。"),
]
FRAMES = [
    ("311c7ec904af3309.jpg", "{city}の八百屋が早朝の市場で仕入れる野菜", "朝5時 ― 市場", "一日は、市場から始まる。", "まだ暗いうちに市場へ。今日並べる野菜は、ここで決まります。"),
    ("7f7a95d332aad3b8.webp", "{city}で今朝仕入れたトマトを確かめる店主の手", "目利き ― 店主の手", "目で見て、手で触って、選ぶ。", "重さ、張り、香り。市場の手は、ごまかしがききません。"),
    ("f9b681d25bfb4072.jpg", "{city}で今朝仕入れた完熟トマト", "旬 ― 完熟", "樹で熟したものだけを、連れて帰る。", "今日の主役は完熟トマト。皮の薄さと甘さで選びました。"),
    ("222bccc1cef4fdb5.jpg", "{city}で今朝仕入れた野菜が並ぶ店先", "開店 ― 店先", "9時、店先に並ぶ。", "値札は店主の手書き。今朝の仕入れが、そのまま今日の品揃えです。"),
    ("d6362196176a0507.webp", "{city}の八百屋のある商店街の通り", "地元 ― {city}", "{city}の台所を、支える。", "「いらっしゃい」の声が響く、いつもの通りで待っています。"),
    ("3bd6b0a02062d0c6.jpg", "{city}で今朝仕入れた野菜と果物が並ぶ店先", "", "", ""),
]

# ---- ここから大きな帯（IMA_SEC）までは、まる八Base（base/index.html の
#      BASE 28 八百屋まる八）のまんま。文言・品目・価格はBase原文どおり。
#      店名・市町村名など市町村ページとして必要な置換だけを行う。
BASE_DEALS = [
    ("完熟トマト（静岡県産）", "樹で赤くなってから採った本物の完熟。皮が薄くて、かじると甘みが広がります。",
     "f9b681d25bfb4072.jpg", "真っ赤に熟したトマトの山", 380, 298, "4個入り"),
    ("春キャベツ（千葉県産）", "巻きがふんわり、葉がやわらかい今だけの味。生で千切りが一番です。",
     "696cff01db3d2ace.jpg", "ずっしり重い春キャベツ", 250, 178, "1玉"),
    ("いちご「とちあいか」（栃木県産）", "酸味が少なくて甘さが濃い。お子さんのおやつに、そのままどうぞ。",
     "d3181ffc082c9e69.jpg", "艶のある真っ赤ないちご", 680, 498, "1パック"),
    ("葉付き大根（練馬区産）", "近郊農家さんから直送。葉はごま油で炒めると絶品です。捨てるところなし。",
     "b4768029f711fdb1.jpg", "葉付きの立派な大根", 220, 150, "1本"),
]
# (画像, alt, 産地, 品名, タグ, タグ種別, 説明, 価格, 単位)
BASE_YASAI = [
    ("f9b681d25bfb4072.jpg", "完熟トマト", "静岡県産", "完熟トマト", "店主おすすめ", "osusume", "サラダにも煮込みにも。ヘタの緑が濃いものが新鮮な証拠。", "¥298", "4個入り"),
    ("696cff01db3d2ace.jpg", "春キャベツ", "千葉県産", "春キャベツ", "", "", "やわらかくて甘い。とんかつ横の千切りが化けます。", "¥178", "1玉"),
    ("10e69f4004d6362a.jpg", "色の濃いにんじん", "徳島県産", "にんじん", "", "", "色が濃く、芯まで甘い。きんぴら・しりしり・カレーに。", "¥158", "3本入り"),
    ("b4768029f711fdb1.jpg", "葉付き大根", "練馬区産", "葉付き大根", "朝採れ", "new", "上はサラダ、下は煮物。部位で味が変わる一本二役。", "¥150", "1本"),
    ("759d1969e654645f.jpg", "青々としたほうれん草", "埼玉県産", "ほうれん草", "", "", "根の赤い部分が甘い。おひたしは根元まで使ってください。", "¥198", "1束"),
    ("c93fdd08e7525d4b.jpg", "艶のあるなす", "高知県産", "なす", "", "", "ハリと艶で選んでいます。焼きなす、揚げ浸しに最適。", "¥248", "4本入り"),
    ("85f343c7638b5f06.jpg", "ブロッコリー", "愛知県産", "ブロッコリー", "", "", "つぼみの締まった濃い緑。茎も甘いので捨てずにどうぞ。", "¥218", "1株"),
    ("577365b079a6a56f.jpg", "きゅうりの山", "宮崎県産", "きゅうり", "", "", "イボがチクチクするのが新鮮な証。板ずりして浅漬けに。", "¥168", "3本入り"),
    ("c65bc17ddf839061.jpg", "じゃがいもの山", "北海道産", "じゃがいも（男爵）", "", "", "ホクホク系の王様。コロッケと肉じゃがはこれで決まり。", "¥298", "1袋 約1kg"),
    ("5c4f1de1590de14f.jpg", "玉ねぎ", "淡路島産", "玉ねぎ", "", "", "甘みが強くて生でも辛くない。サラダに薄くスライスして。", "¥328", "ネット入り 約1kg"),
    ("93c729e5367308a2.jpg", "色とりどりのパプリカとピーマン", "茨城県産ほか", "パプリカ 3色", "", "", "赤・黄・オレンジの彩りセット。炒め物が一気に華やかに。", "¥358", "3個入り"),
    ("311c7ec904af3309.jpg", "店先に並ぶそのほかの野菜いろいろ", "店主にお声がけを", "季節の野菜いろいろ", "", "", "れんこん、里芋、ねぎ、きのこ類…店頭に並びきらない分は奥にあります。気軽に聞いてください。", "時価", "入荷次第"),
]
BASE_KUDAMONO = [
    ("d3181ffc082c9e69.jpg", "いちご とちあいか", "栃木県産", "いちご「とちあいか」", "店主おすすめ", "osusume", "甘さ濃厚、酸味控えめ。ヘタ側まで赤いのが完熟の印。", "¥498", "1パック"),
    ("f55a912b9704ff76.jpg", "温州みかん", "愛媛県産", "温州みかん", "", "", "皮が薄くて房がやわらかい。こたつのお供に箱買いもどうぞ。", "¥580", "ネット入り 約1kg"),
    ("7622743e18559e0e.jpg", "真っ赤なりんご", "青森県産", "りんご「サンふじ」", "", "", "蜜入りの見分け方は店主が教えます。シャキッと甘い。", "¥198", "1個"),
    ("75f97af384df3b4b.jpg", "色とりどりのぶどう", "山梨県産", "ぶどう食べ比べ", "", "", "巨峰・シャインマスカットなど、その日の良い房を店頭で。", "¥780〜", "1房"),
    ("bae670ed9b29d149.jpg", "バナナの房", "フィリピン産", "バナナ", "", "", "シュガースポットが出るまで待つと甘さ倍増。朝食に。", "¥158", "1房"),
    ("222bccc1cef4fdb5.jpg", "季節の果物が並ぶ店先", "旬の便り", "季節の果物いろいろ", "", "", "梨、柿、キウイ、メロン…旬は短いです。入荷したらお知らせに載せます。", "時価", "入荷次第"),
]


def base_grid(items, city):
    out = ""
    for img, alt, origin, nm, tag, tag_kind, ds, yen, unit in items:
        tag_html = f'<span class="gtag gtag-{tag_kind}">{esc(tag)}</span>' if tag else ""
        item_alt = f"{city}で今朝仕入れた{nm}"
        out += (f'<article class="gcard"><img src="/base/assets/{img}?v=20261221" alt="{esc(item_alt)}" loading="lazy" decoding="async">'
                f'<div class="body"><div class="origin">{esc(origin)}</div>'
                f'<div class="nm">{esc(nm)}{tag_html}</div><p class="ds">{esc(ds)}</p>'
                f'<div class="pr"><span class="yen">{esc(yen)}</span><span class="unit">{esc(unit)}</span></div>'
                f'</div></article>\n')
    return out


# 店主のおすすめ・目利きの話（Base原文どおり。大きな帯の直後に置く）
MEKIKI_SEC = """<section id="tenshu">
<div class="sec-head"><span class="no">MEKIKI</span><h2>店主のおすすめ・目利きの話</h2></div>
<p class="sec-lead">「いらっしゃい！今日はね——」が口癖の三代目店主。威勢の良さと目利きには、商店街でちょっとした評判があります。</p>
<div class="owner">
<div class="photo"><img src="/base/assets/222bccc1cef4fdb5.jpg?v=20261221" alt="%%CITY%%で今朝仕入れた野菜と果物が並ぶ、まる八の売り場" loading="lazy" decoding="async"></div>
<div class="voice">
<div class="who">三代目店主 丸山 八郎<small>まるやま はちろう／市場歴30年・毎朝5時に仕入れ</small></div>
<blockquote><p>「八百屋はね、野菜を売ってるんじゃないんですよ。『今夜なに作ろう』っていう楽しみを売ってるんです。だから僕は、買ってくれた人の食卓まで想像して声をかけます。『その大根、葉っぱも食べてね』って。」</p></blockquote>
<ul class="mekiki">
<li><span class="k">目利き</span><span><strong>トマトはヘタを見る。</strong>緑が濃くてピンと立っているものほど、樹で長く育った証拠です。</span></li>
<li><span class="k">目利き</span><span><strong>キャベツは重さより「ふんわり感」。</strong>春キャベツは軽くてやわらかいものが甘い。冬は逆に、ずっしり重いものを。</span></li>
<li><span class="k">目利き</span><span><strong>大根は葉で選ぶ。</strong>葉がシャキッとしている大根は、掘りたてで水分がたっぷりです。</span></li>
<li><span class="k">約束</span><span><strong>食べておいしくなかったら、言ってください。</strong>次はもっと良いものを選ぶ目安になります。それが三代続いた理由だと思っています。</span></li>
</ul>
</div>
</div>
</section>
"""


def h_int(key, salt=""):
    return int(hashlib.sha256((key + salt).encode()).hexdigest()[:8], 16)


def pick(pool, key, salt, n):
    """決定的に n 件選ぶ（市町村ごとに顔ぶれと並びが変わる）。"""
    return sorted(pool, key=lambda x: h_int(key, salt + str(x)))[:n]


def price(base, key, salt):
    # 決定的に ±20% 程度、8円刻み（末尾8の八百屋価格）
    delta = (h_int(key, salt) % 41 - 20) / 100.0
    v = int(base * (1 + delta))
    return max(58, v - (v % 10) + 8)


def esc(s):
    return html.escape(s, quote=True)

# 県内で短縮すると同名になる7組は、区分を残す（釧路市店/釧路町店など）。
KEEP_SUFFIX = {
    ("北海道", "釧路市"), ("北海道", "釧路町"),
    ("福井県", "越前市"), ("福井県", "越前町"),
    ("長野県", "松川町"), ("長野県", "松川村"),
    ("岐阜県", "白川町"), ("岐阜県", "白川村"),
    ("広島県", "府中市"), ("広島県", "府中町"),
    ("高知県", "土佐市"), ("高知県", "土佐町"),
    ("高知県", "四万十市"), ("高知県", "四万十町"),
}

def short_name(city, pref=None):
    """店名用: 川越市→川越（末尾の市/町/村/区を落とす）。
    県内で同名になる7組（KEEP_SUFFIX）だけ区分を残す。"""
    if (pref, city) in KEEP_SUFFIX:
        return city
    return re.sub(r"(市|町|村|区)$", "", city) or city



def head(title, desc, canonical, keywords=None):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="keywords" content="{esc(keywords)}">' + chr(10) if keywords else ""}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://dx-taro.com/base/assets/f9b681d25bfb4072.jpg?v=20261221">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">
<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">
<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">
<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">
<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">
<link rel="stylesheet" href="/maruhachi/assets/maruhachi.css?v=20261226e">
<link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


IMA_SEC = """<section class="ima-sec" style="padding-bottom:28px"><p class="ima-kick">八百屋は毎日が新鮮が売り！<br>情報も毎日が新鮮に！</p><h2>お店のサイトが、広告になる！</h2><p class="ima-lead">今日の入荷も、特売も、オススメだって、その日の朝にサイトへ掲載！<br>じぶんでサイト作成ならSNS投稿するように簡単に毎朝サイトを更新できる！</p><p style="margin:36px 0 0"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" style="display:inline-block;background:#ff5a00;color:#fff;font-weight:900;font-size:clamp(17px,2.4vw,22px);padding:18px 38px;border-radius:999px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.35)">DX-taro じぶんでサイト作成で作ってみる →</a></p><p style="margin:28px auto 0;max-width:760px;font-size:clamp(15px,2vw,18px);line-height:1.9;font-weight:700">コンシェルジュ機能搭載でAIに繋げば、AIがすべて誘導。誰でも簡単にサイトが作れます！</p></section>"""
RED_TAPE = """<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener"><span class="dx-red-tape-in"><span class="dx-red-tape-half"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span><span class="dx-red-tape-half" aria-hidden="true"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span></span></a>"""

# 本日の特売の上に流す斜め赤帯（左が高く右へ下がる2度）
AD_TAPE = """<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener" style="margin-top:34px;margin-bottom:10px;width:104vw;margin-left:calc(50% - 52vw);transform:rotate(2deg);box-shadow:0 10px 24px rgba(168,22,22,.35)"><span class="dx-red-tape-in" style="animation-duration:46s"><span class="dx-red-tape-half"><span>今や、スマホを持ってない人を探す方が大変な時代に今だに広告に頼ってませんか？　◆　自身のサイトが、ただの名刺代わりではなく、最高の広告枠として活用できる時代が到来！</span><i>◆</i><span aria-hidden="true">今や、スマホを持ってない人を探す方が大変な時代に今だに広告に頼ってませんか？　◆　自身のサイトが、ただの名刺代わりではなく、最高の広告枠として活用できる時代が到来！</span><i aria-hidden="true">◆</i></span><span class="dx-red-tape-half" aria-hidden="true"><span aria-hidden="true">今や、スマホを持ってない人を探す方が大変な時代に今だに広告に頼ってませんか？　◆　自身のサイトが、ただの名刺代わりではなく、最高の広告枠として活用できる時代が到来！</span><i aria-hidden="true">◆</i><span aria-hidden="true">今や、スマホを持ってない人を探す方が大変な時代に今だに広告に頼ってませんか？　◆　自身のサイトが、ただの名刺代わりではなく、最高の広告枠として活用できる時代が到来！</span><i aria-hidden="true">◆</i></span></span></a>"""


# 旬のカレンダーの上にも、ヒーロー下と同じ緑の帯を。ここは角度をつけて流す
_BAND_PHRASE = ('<span>八百屋は毎日が<em>新鮮</em>が売り！</span><i>◆</i>'
                '<span>情報も毎日が<em>新鮮</em>に！</span><i>◆</i>'
                '<span>お店のサイトが、広告になる！</span><i>◆</i>')
SEASON_BAND = ('<div class="season-band-wrap" aria-hidden="true">'
               '<div class="season-band"><div class="season-band-in">'
               + _BAND_PHRASE * 4 + _BAND_PHRASE * 4 +
               '</div></div></div>')


# 配達のご案内の上に、野菜や果物の画像だけが流れ続ける横帯（緑の地色なし、画像は大きく）
_FLOW_IMGS = "".join(
    f'<figure class="flow-card"><img src="/base/assets/{img}?v=20261221" alt="%%CITY%%で今朝仕入れた{_nm}" loading="lazy" decoding="async"></figure>'
    for img, _alt, _origin, _nm, _tag, _kind, _ds, _yen, _unit
    in BASE_YASAI + BASE_KUDAMONO)
FLOW_BAND = ('<div class="flow-band-wrap" aria-hidden="true">'
             '<div class="flow-band"><div class="flow-band-in">'
             + _FLOW_IMGS + _FLOW_IMGS +
             '</div></div></div>')


CONTACT_BUTTON = '<button type="button" class="dx-contact-open-btn" data-contact-source="maruhachi" data-open-contact>問い合わせする</button>'
CONTACT_MODAL = '<div class="dx-contact-modal" id="dxContactModal" data-contact-source="maruhachi" data-contact-store="八百屋まる八" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">商品・配達・贈答のご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>商品・入荷について</option><option>配達・定期配達の相談</option><option>贈答用果物の相談</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="maruhachi" data-close-contact>閉じる</button></div></div></div>'


FOOTER = f"""<p class="dx-madewith" style="margin:0;padding:16px 20px;background:#f7f7f5;color:#555;font-size:12.5px;line-height:1.8;text-align:center">このサイトは<a href="https://dx-taro.com/builder/" style="color:#e65100;text-decoration:underline">じぶんでサイト作成</a>で作ったサイトとなります。じぶんでサイト作成では、今までのノーコードツールで作れなかったようなこんなサイトまで自在に作る事が可能です。</p>
<footer class="dxfoot"><div class="dx-tape"><div>AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ </div></div><div class="dx-vtape">AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ </div><div class="dxf-rings" aria-hidden="true">
          <div class="dxf-rings-in" id="jarvis">
            <svg class="dxf-rings-svg" viewBox="0 0 600 600" fill="none">
              <g class="dxf-ring-a">
                <circle cx="300" cy="300" r="288" stroke="rgba(87,200,255,.4)" stroke-width="1.5" stroke-dasharray="4 14" />
                <circle cx="300" cy="300" r="288" stroke="rgba(255,164,31,.9)" stroke-width="3" stroke-dasharray="70 1738" stroke-linecap="round" />
              </g>
              <g class="dxf-ring-b">
                <circle cx="300" cy="300" r="258" stroke="rgba(255,150,40,.45)" stroke-width="10" stroke-dasharray="26 42 90 42" />
                <circle cx="300" cy="300" r="244" stroke="rgba(140,200,255,.32)" stroke-width="1.5" stroke-dasharray="2 9" />
              </g>
              <g class="dxf-ring-c">
                <circle cx="300" cy="300" r="196" stroke="rgba(255,164,31,.6)" stroke-width="2" stroke-dasharray="150 60 30 60" />
                <circle cx="300" cy="12" r="4" fill="#57c8ff" />
                <circle cx="588" cy="300" r="4" fill="#ffa41f" />
              </g>
            <g class="dxf-ring-b"><circle cx="300" cy="300" r="272" stroke="rgba(255,180,80,.5)" stroke-width="4" stroke-dasharray="8 18 40 18"/><circle cx="300" cy="300" r="228" stroke="rgba(255,140,40,.55)" stroke-width="7" stroke-dasharray="18 30 70 30"/></g><g class="dxf-ring-a"><circle cx="300" cy="300" r="210" stroke="rgba(140,200,255,.35)" stroke-width="1.5" stroke-dasharray="3 10"/><circle cx="300" cy="300" r="176" stroke="rgba(255,190,90,.65)" stroke-width="5" stroke-dasharray="34 22 12 22"/></g><g class="dxf-ring-c"><circle cx="300" cy="300" r="152" stroke="rgba(255,150,40,.5)" stroke-width="9" stroke-dasharray="22 36 58 36"/><circle cx="300" cy="300" r="128" stroke="rgba(255,210,130,.7)" stroke-width="2" stroke-dasharray="90 40 20 40"/></g></svg>
            <div class="dxf-core"></div><div class="dxf-pulse"></div></div></div><div class="dx-in"><a class="dx-logo" href="https://dx-taro.com/" target="_blank" rel="noopener"><span class="dx-bars"><i></i><i></i><i></i><i></i></span><span class="dx-name">DX<em>-</em>taro<em class="dot">.</em></span></a><p class="dx-tag">AIと話すだけで、<br>ホームページ公開。</p><p class="dx-links"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" class="b1">じぶんでサイト作成 →</a><a href="https://dx-taro.com/base/" target="_blank" rel="noopener" class="b2">Base一覧 →</a><a href="https://dx-taro.com/parts/" target="_blank" rel="noopener" class="b3">部品カタログ →</a></p><p class="dx-note">運営：Everyone's合同会社<br>※このページはDX-taroのサイト見本をもとに作られた架空の店舗ページです。実在の店舗ではありません。</p></div></footer>
{CONTACT_MODAL}
<script src="/maruhachi/assets/maruhachi.js?v=20261226e"></script>
<script src="/assets/contact-modal.js?v=20261226b"></script>
</body>
</html>
"""


def store_page(row, neighbors):
    pref, city, region = row["prefecture"], row["municipality"], row["region"]
    slug = row["slug"]
    key = row["jis_code"]
    short = short_name(city, pref)
    store = f"八百屋まる八 {short}店"
    produce = REGION_PRODUCE.get(region, REGION_PRODUCE["関東"])
    lead = LEADS[h_int(key, "lead") % len(LEADS)].format(city=city, short=short)
    local = LOCAL_TEXT[h_int(key, "local") % len(LOCAL_TEXT)].format(
        pref=pref, city=city, short=short, region=region, produce=produce[0][0])
    canonical = f"{SITE}/maruhachi/{slug}/"
    title = f"{store}｜{pref}{city}の八百屋 ― 今朝仕入れたものが、今日いちばん旨い"
    desc = (f"{pref}{city}の八百屋・青果店「八百屋まる八 {short}店」。{city}で野菜や果物をお探しなら、"
            f"お近くの八百屋・果物屋として毎朝市場で目利きして仕入れる新鮮な野菜、旬の果物、青果を"
            f"今日いちばん安くお届けします。本日の特売もご案内します。")
    keywords = f"まる八、{pref}、{city}、八百屋、青果店、野菜、果物、果物屋、青果、新鮮、旬、特売"

    frames = ""
    for fi, (img, alt, step, big, small) in enumerate(FRAMES):
        cap = ""
        if big:
            cap = (f'<div class="cap"><span class="step">{esc(step.format(city=city))}</span>'
                   f'<p class="big">{esc(big.format(city=city))}</p>'
                   f'<p class="small">{esc(small.format(city=city))}</p></div>')
        frames += (f'<div class="frame"><img src="/base/assets/{img}?v=20261221" alt="{esc(alt.format(city=city))}" decoding="async" loading="eager"{' fetchpriority="high"' if fi == 0 else '' }>'
                   f'<div class="shade"></div>{cap}</div>\n')

    morning_items = ""
    rotated = produce[h_int(key, "rot") % len(produce):] + produce[:h_int(key, "rot") % len(produce)]
    units = ["1個", "1袋", "1束", "1パック"]
    for i, (name, note) in enumerate(rotated):
        morning_items += (f"<li>{esc(name)}（{esc(pref)}産）<small>{esc(note)}</small>"
                          f'<span class="p">¥{price(180 + i * 60, key, "m" + str(i))} / {units[i % 4]}</span></li>\n')
    for i, (name, note, unit, base) in enumerate(pick(COMMON_ITEMS, key, "morning", 4)):
        morning_items += (f"<li>{esc(name)}<small>{esc(note)}</small>"
                          f'<span class="p">¥{price(base, key, "x" + name)} / {esc(unit)}</span></li>\n')

    # 品揃え（カテゴリごとに顔ぶれを変える）
    cat_defs = [
        ("葉物・根菜", "毎日の味噌汁と炒め物に", COMMON_ITEMS[1:14]),
        ("果物", "食べごろを見極めて並べます", COMMON_ITEMS[23:32]),
        ("地場・旬の野菜", f"{region}の恵みを中心に", None),
        ("食卓の脇役", "卵・豆腐・漬物まで揃います", COMMON_ITEMS[32:]),
    ]
    cat_cards = ""
    for cat_name, cat_note, pool in cat_defs:
        if pool is None:
            names = [n for n, _ in rotated]
        else:
            names = [n for n, _, _, _ in pick(pool, key, "cat" + cat_name, 5)]
        cat_cards += (f'<div class="card"><h3>{esc(cat_name)}</h3><p>{esc(cat_note)}。</p>'
                      f'<p class="cat-items">{"・".join(esc(n) for n in names)}</p></div>\n')

    # 旬のカレンダー
    season_cards = ""
    for s_name, s_note, s_items in SEASONS:
        items = list(s_items)
        # 地場産品を季節カードに1品ずつ混ぜる
        items[h_int(key, "season" + s_name) % len(items)] = produce[h_int(key, "sp" + s_name) % len(produce)][0]
        season_cards += (f'<div class="card"><h3>{esc(s_name)} ― {esc(s_note)}</h3>'
                         f'<p class="cat-items">{"・".join(esc(n) for n in items)}</p></div>\n')

    tip_cards = "".join(
        f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>\n'
        for t, d in pick(TIPS, key, "tips", 3))
    promise_cards = "".join(
        f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d.format(city=city, short=short))}</p></div>\n'
        for t, d in pick(PROMISES, key, "promise", 3))
    menu = MENUS[h_int(key, "menu") % len(MENUS)]
    menu_items = "".join(f"<li>{esc(m)}</li>\n" for m in menu)

    # 店舗情報（営業時間・定休日は店ごとに少し変える）
    open_hour = ["9:00", "9:00", "8:30", "10:00"][h_int(key, "open") % 4]
    close_hour = ["19:00", "19:30", "18:30", "20:00"][h_int(key, "close") % 4]
    holiday = ["日曜日", "水曜日", "日曜・祝日", "不定休（市場休みに準じます）"][h_int(key, "holiday") % 4]

    # 本日の特売はBaseのまんま（品目・文言・価格ともBase原文どおり）
    deals = ""
    for name, ds, img, alt, was, now, unit in BASE_DEALS:
        deals += f"""<article class="deal"><span class="flag">目玉！</span>
<img src="/base/assets/{img}?v=20261221" alt="{esc(city)}で今朝仕入れた{esc(name.split('（')[0])}" loading="lazy" decoding="async">
<div class="body"><div class="nm">{esc(name)}</div><div class="ds">{esc(ds)}</div>
<div class="pr"><span class="was">通常 ¥{was}</span><span class="now">¥{now}</span> <span class="tax">/ {unit} 税込</span></div></div></article>\n"""

    ticker_items = "".join(
        f"<span>● 本日の特売：{esc(d[0])} ¥{d[5]}</span>" for d in BASE_DEALS)
    ticker_items += f"<span>● {esc(short)}店、今日も旬が揃ってます</span><span>● 配達は¥2,000以上で無料</span>"

    neighbor_links = "".join(
        f'<a href="/maruhachi/{n["slug"]}/">{esc(n["municipality"])}の八百屋｜まる八 {esc(short_name(n["municipality"], n["prefecture"]))}店</a>' for n in neighbors)

    return head(title, desc, canonical, keywords) + f"""<div class="scrub" id="scrub">
<div class="scrub-stage"><div><a class="claim-chip claim-chip--scrub" href="#claim"><span class="cc-first">先着1店だけ</span><span>このURL、引き継げます</span><span class="cc-arrow">↓</span></a></div>
{frames}<div class="final" id="scrubFinal"><div>
<span class="badge">📅 <span data-today>本日</span>の店先から ― {esc(pref)}{esc(city)}</span>
<h1>野菜は、{esc(short)}で今朝仕入れたものが、<br>今日1番安い！</h1>
<p class="lead">{esc(store)}。{esc(lead)}</p>
<div class="cta"><a class="btn btn-red" href="#tokubai">本日の特売を見る</a><a class="btn btn-ghost" href="#haitatsu">配達のご案内</a></div>
</div></div>
<div class="hint" id="scrubHint">SCROLL ↓</div>
<div class="progress" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
</div>
</div>
<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 {esc(short)}店</div><div class="sub">{esc(pref)}{esc(city)} ― 毎朝5時、市場から</div></div>
<nav class="main" aria-label="メインメニュー">
<a href="#tokubai">本日の特売</a><a href="#yasai">野菜</a><a href="#kudamono">果物</a><a href="#tenshu">店主の目利き</a><a href="#haitatsu">配達</a><a href="#info">店舗情報</a>
</nav></div></header>
<div class="ticker" aria-hidden="true"><div class="ticker-in">{ticker_items}{ticker_items}</div></div>
<main>
<section id="shiire"><div class="morning">
<h3>🌅 今朝の仕入れ <span style="color:var(--soft);font-size:14px">― <span data-today>本日</span> 朝6:30 更新</span></h3>
<p style="margin:0;color:var(--soft);font-size:14px">店主が今朝、市場で競り落としてきたもの。{esc(short)}店の日替わりです。売り切れたらごめんなさい。</p>
<ul>
{morning_items}</ul></div></section>
{AD_TAPE}
<section id="tokubai">
<div class="sec-head"><span class="no">TOKUBAI</span><h2>本日の特売</h2></div>
<p class="sec-lead">値札は毎朝、店主の手書き。今日の目玉はこの4品——どれも「今夜の食卓にちょうどいい」ものばかりです。価格は税込です。</p>
<div class="deals">
{deals}</div></section>
<section id="yasai">
<div class="sec-head"><span class="no">YASAI</span><h2>野菜</h2></div>
<p class="sec-lead">定番から旬の走りまで、今日の店先に並んでいる野菜です。価格は税込・店頭価格です（市場の入荷で日々変わります）。</p>
<div class="grid">
{base_grid(BASE_YASAI, city)}</div></section>
<section id="kudamono">
<div class="sec-head"><span class="no">KUDAMONO</span><h2>果物</h2></div>
<p class="sec-lead">果物は「食べごろ」で仕入れます。今日買って、今日明日が一番おいしいものだけ。贈答用の箱詰めも承ります。</p>
<div class="grid">
{base_grid(BASE_KUDAMONO, city)}</div></section>
{IMA_SEC}{RED_TAPE}
{MEKIKI_SEC.replace('%%CITY%%', esc(city))}<section id="local">
<div class="sec-head"><span class="no">LOCAL</span><h2>{esc(city)}の旬、地元の味</h2></div>
<p class="sec-lead">{esc(local)}</p>
<div class="cards">
{''.join(f'<div class="card"><h3>{esc(n)}</h3><p>{esc(d)}。{esc(pref)}の旬として、{esc(short)}店の店先に並びます。</p></div>' for n, d in produce)}
</div></section>
<section id="shina">
<div class="sec-head"><span class="no">LINEUP</span><h2>{esc(short)}店の品揃え</h2></div>
<p class="sec-lead">野菜と果物はもちろん、卵・豆腐・漬物まで。{esc(city)}の毎日の食卓は、まる八一軒で揃います。顔ぶれは季節と、その朝の市場で変わります。</p>
<div class="cards">
{cat_cards}</div></section>
{SEASON_BAND}
<section id="season">
<div class="sec-head"><span class="no">SEASON</span><h2>旬のカレンダー</h2></div>
<p class="sec-lead">旬のものは、旨くて安い。{esc(pref)}{esc(short)}店では、季節ごとに店先の主役が入れ替わります。時期が来たら、真っ先に並べます。</p>
<div class="cards">
{season_cards}</div></section>
<section id="kondate">
<div class="sec-head"><span class="no">MENU</span><h2>今夜の献立、店主のおすすめ</h2></div>
<div class="morning"><h3>🍚 今日の仕入れで作るなら</h3>
<ul>
{menu_items}</ul>
<p style="margin:12px 0 0;color:var(--soft);font-size:14px">材料は全部、今日の店先に揃っています。「献立に迷ったら、まる八に聞く」それで大丈夫です。</p></div>
<div class="cards">
{tip_cards}</div></section>
{FLOW_BAND.replace('%%CITY%%', esc(city))}
<section id="haitatsu">
<div class="sec-head"><span class="no">DELIVERY</span><h2>配達のご案内</h2></div>
<div class="cards">
<div class="card"><h3>{esc(city)}内、配達します</h3><p>¥2,000以上のお買い上げで配達無料。重い野菜も、まとめ買いもお任せください。</p></div>
<div class="card"><h3>飲食店・施設の定期配達</h3><p>{esc(city)}の飲食店や施設向けに、毎朝の仕入れに合わせた定期配達も承ります。</p></div>
<div class="card"><h3>贈答用果物の箱詰め</h3><p>季節の果物を箱詰めして発送します。大切な方への贈り物にどうぞ。</p></div>
</div></section>
<section id="yakusoku">
<div class="sec-head"><span class="no">PROMISE</span><h2>まる八{esc(short)}店の約束</h2></div>
<p class="sec-lead">八百屋は、信用で成り立つ商売です。{esc(city)}で長く続けられるよう、店主が守っていることです。</p>
<div class="cards">
{promise_cards}</div></section>
<section id="info">
<div class="sec-head"><span class="no">SHOP INFO</span><h2>店舗情報</h2></div>
<div class="morning"><ul class="info-list">
<li><span>店名</span>{esc(store)}</li>
<li><span>所在地</span>{esc(pref)}{esc(city)}内</li>
<li><span>営業時間</span>{open_hour} 〜 {close_hour}（売り切れ次第、早じまいあり）</li>
<li><span>定休日</span>{esc(holiday)}</li>
<li><span>配達エリア</span>{esc(city)}内（¥2,000以上で配達無料）</li>
<li><span>お支払い</span>現金・各種キャッシュレス決済</li>
<li><span>お問い合わせ</span>{CONTACT_BUTTON}</li>
</ul></div></section>
<section id="faq">
<div class="sec-head"><span class="no">FAQ</span><h2>よくある質問</h2></div>
<div class="faq">
<details><summary>{esc(city)}内で配達してもらえますか？</summary><p>はい。{esc(city)}内なら¥2,000以上のお買い上げで配達無料です。重い野菜やまとめ買いの日は、ぜひご利用ください。</p></details>
<details><summary>飲食店ですが、定期配達はできますか？</summary><p>{esc(city)}の飲食店・施設向けに、毎朝の仕入れに合わせた定期配達を承ります。必要な品目と量を教えてください。</p></details>
<details><summary>贈答用の果物はありますか？</summary><p>季節の果物を箱詰めして発送します。時期によって中身が変わるので、店先で一番いいものを選んで詰めます。</p></details>
<details><summary>欲しい野菜が店先にないときは？</summary><p>声をかけてください。翌朝の市場で探してきます。地場のもの、珍しいもの、量の多い注文も相談に応じます。</p></details>
<details><summary>値段は毎日変わりますか？</summary><p>仕入れ値で変わります。安く仕入れた日は安く売るのがまる八のやり方です。値札は毎朝、店主の手書きです。</p></details>
</div></section>
<section>
<div class="claim" id="claim">
<p class="claim-kick">先着1店だけ</p>
<h2>この{esc(city)}の八百屋ページ、<br>あなたのお店に引き継げます。</h2>
<p>「{esc(city)}　八百屋」で検索して、このページが出てきましたか。このページは、DX-taroのサイト見本「八百屋 まる八」をもとに作られた架空の店舗ページです。今ご覧になられたということは検索で目に入ったということかと思います。このように「じぶんでサイト作成」でサイトを作るとドメインパワーでSEO対策が簡単に万全にすることが可能です。また、{esc(pref)}{esc(city)}で八百屋を営む方、{esc(city)}でお店を始めたい方は、<strong class="claim-first">先着1店だけ</strong>、このページを引き継げます。毎月3,800円で、検索に出てくる広告枠を持ちながら、編集は自在です。</p>
<p class="claim-price">ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。</p>
<ol class="claim-steps">
<li>申し込みのときに、このURLを書いてください（下のボタンで自動で入ります）</li>
<li>契約後、このURLをあなたのお店のページのURLとしてご利用頂けます。</li>
<li>導入後はAIと話して、店名も品揃えも自由に編集できます。</li>
</ol>
<p class="claim-url">{canonical}</p>
<p><a class="btn btn-red" href="https://dx-taro.web.app/signup?claim={urllib.parse.quote(canonical, safe='')}">このURLで申し込む</a></p>
<p><a class="btn claim-btn2" href="/maruhachi/business/">ビジネス視点での考え方はこちら →</a></p>
<p class="claim-note">※ {esc(city)}で営業している、または開業予定のお店が対象です。1つの{esc(row["type"])}につき1店だけです。検索順位を保証するものではありません。申し込みだけでは反映されません。仮置きもされませんので、後から申し込んだ方が先に決済された場合、取れない場合がございますので、申し込み後に速やかに決済される事をおすすめ致します。</p>
</div></section>
<section>
<div class="sec-head"><span class="no">NEARBY</span><h2>{esc(pref)}のまる八</h2></div>
<div class="neighbors">{neighbor_links}<a href="/maruhachi/{row['prefecture_slug']}/">{esc(pref)}の全店舗</a></div>
</section>
</main>
""" + FOOTER


def pref_page(pref, pref_slug, rows):
    canonical = f"{SITE}/maruhachi/{pref_slug}/"
    title = f"八百屋まる八 {pref}の店舗一覧｜全{len(rows)}市町村"
    desc = (f"{pref}の「八百屋　まる八」のお店一覧。{pref}で野菜や果物をお探しなら、"
            f"お近くのまる八で市町村ごとにご覧ください。毎朝市場で目利きして仕入れる新鮮な野菜、"
            f"旬の果物を今日いちばん安くお届けします。本日の特売もご案内します。")
    keywords = f"まる八、{pref}、八百屋、青果店、野菜、果物、果物屋、青果、新鮮、旬、特売"
    items = "".join(f'<li><a href="/maruhachi/{r["slug"]}/">{esc(r["municipality"])}の八百屋｜まる八 {esc(short_name(r["municipality"], r["prefecture"]))}店</a></li>\n' for r in rows)
    return head(title, desc, canonical, keywords) + f"""<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 {esc(pref)}</div><div class="sub">全{len(rows)}市町村に、まる八。</div></div>
<nav class="main"><a href="/maruhachi/">全国の店舗一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">STORES</span><h1>{esc(pref)}の八百屋一覧</h1></div>
<p class="sec-lead">{esc(pref)}の全{len(rows)}市町村に、八百屋まる八の店ページがあります。お住まいの市町村の店をどうぞ。</p>
<ul class="index-list">
{items}</ul><p style="margin-top:24px">{CONTACT_BUTTON}</p></section>
</main>
""" + FOOTER


def index_page(prefs, total):
    canonical = f"{SITE}/maruhachi/"
    title = f"八百屋まる八 全国の店舗一覧｜全{total}市町村"
    desc = f"八百屋まる八は全国{total}市町村に店ページを持つ架空の八百屋チェーンです。全店、動画スクラブで朝の店先をお届けします。"
    items = "".join(
        f'<li><a href="/maruhachi/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    keywords = "まる八、全国、八百屋、青果店、野菜、果物、果物屋、青果、新鮮、旬、特売"
    return head(title, desc, canonical, keywords) + f"""<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 全国</div><div class="sub">全国{total}市町村に、まる八。</div></div>
<nav class="main"><a href="/base/#/base/yaoya">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">ALL STORES</span><h1>全国の八百屋一覧</h1></div>
<p class="sec-lead">八百屋まる八は、全国{total}市町村すべてに店ページがある架空の八百屋です。どの店も、スクロールで朝の市場から店先までを辿る動画スクラブで始まります。あなたの市町村のまる八をどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
<section><div class="note">
<h2 style="font-size:22px">まる八について</h2>
<p>この全国展開は、DX-taro「じぶんでサイト作成」の見本（Base）である八百屋まる八を、全国の市町村に広げたものです。各市町村のページは、先着1店だけ、そのURLのまま本物のお店のページに引き継げます。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p><a class="btn btn-red" href="/builder/">じぶんでサイト作成を見る</a> {CONTACT_BUTTON}</p>
</div></section>
</main>
""" + FOOTER


def business_page():
    return '<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">\n<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">\n<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">\n<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">\n<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">\n<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">\n<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">\n<meta name="description" content="八百屋まる八の全国展開ページを、ビジネス視点で見ると。チェーン店が強い中で、検索に出てくるURLと「まる八」という名前を、月額3,800円（税別）で使える企画の考え方。">\n<link rel="canonical" href="https://dx-taro.com/maruhachi/business/">\n<meta property="og:type" content="website">\n<meta property="og:title" content="このURL、ビジネス視点で見ると。｜八百屋 まる八">\n<meta property="og:description" content="検索に出てくるURLと「まる八」という名前を、月額3,800円（税別）で使える企画を、ビジネス視点で。">\n<meta property="og:url" content="https://dx-taro.com/maruhachi/business/">\n<meta property="og:image" content="https://dx-taro.com/base/assets/f9b681d25bfb4072.jpg?v=20261221">\n<meta name="twitter:card" content="summary_large_image"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>このURL、ビジネス視点で見ると。｜八百屋 まる八</title><style>:root{--main:#1e6b34;--accent:#d63a1f;--cream:#f7f3e8;--ink:#1d2a1a;--line:#e2dcc8;--mark:#ffe08a}\n*{box-sizing:border-box}body{margin:0;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;color:var(--ink);background:var(--cream);line-height:1.9}\nheader{background:var(--main);color:#fff;padding:14px 20px;font-weight:900;letter-spacing:.04em}\nheader small{display:block;font-weight:700;opacity:.85;font-size:12px;letter-spacing:.25em}\nmain{max-width:760px;margin:0 auto;padding:36px 20px 64px}\n.kick{color:var(--accent);font-weight:900;letter-spacing:.3em;font-size:12px}\nh1{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:clamp(28px,6vw,44px);line-height:1.35;margin:10px 0 18px}\n.lead{font-size:17px;font-weight:700}\nsection{background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px 26px 10px;margin:26px 0}\nh2{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:23px;line-height:1.45;margin:0 0 12px;color:var(--main)}\n.no{color:var(--accent);font-weight:900;letter-spacing:.25em;font-size:12px}\np{margin:0 0 16px}\nstrong.hl{background:linear-gradient(transparent 62%,var(--mark) 62%)}\n.claim{background:var(--main);color:#fff;border-radius:18px;padding:28px 26px;margin:34px 0}\n.claim h2{color:#fff}.claim .price{font-size:20px;font-weight:900}\n.btn{display:inline-block;background:#fff;color:var(--main);font-weight:900;text-decoration:none;border-radius:999px;padding:12px 26px;margin:8px 0}\n.note{font-size:13px;opacity:.9}\nfooter{text-align:center;font-size:12.5px;color:#666;padding:20px;line-height:1.8}\n.back{font-weight:800;color:var(--main)}\n</style><link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b"><script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({\'gtm.start\':new Date().getTime(),event:\'gtm.js\'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!=\'dataLayer\'?\'&l=\'+l:\'\';j.async=true;j.src=\'https://www.googletagmanager.com/gtm.js?id=\'+i+dl;f.parentNode.insertBefore(j,f);})(window,document,\'script\',\'dataLayer\',\'GTM-MV2Q72HJ\');</script>\n</head>\n<body>\n<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MV2Q72HJ" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><header><small>全国展開シリーズ</small>八百屋 まる八</header><main>\n<p class="kick">BUSINESS VIEW</p><h1>このURL、ビジネス視点で見ると。</h1><p class="lead">今、街を見渡すとほぼチェーン店で溢れかえっており、そのチェーン店が強い中で、この企画は、様々なビジネス要素を含んだ企画となっております。</p>\n<section><span class="no">01 / SEO</span><h2>検索に出てくるURLを、そのまま使える。</h2><p>まずは、SEOに特化している事で、このURLを使い、その地域での主力なキーワードで上位表示されるところが出て来ます。</p>\n<p>SEOは専門業でも、必ずトップに出しますというのは至難の技。トップでなくとも1ページ目に出てくる事が大切ですが、かなり難しい。これを個々のお店でやるとそもそもドメインに力がないから、より難しい事になります。</p>\n<p>それを、上がってきたドメインを<strong class="hl">月額3,800円</strong>で使えるというのは、経営目線としては最高に価値のあるものです。</p></section><section><span class="no">02 / NAME</span><h2>「まる八」という名前ごと、使ってしまう。</h2><p>また、冒頭にも書いたように、このチェーン店が強い中で、このURLを使いお店のPRに使うという使い方の他に、この「まる八」を名前として使ってしまう方法です。</p>\n<p>日本中にある「まる八」という八百屋のこの地域のお店として展開するという事は、それもビジネス視点としては強い吸引力となりうると考えられます。八百屋は他の街から来てもらう店というより、地域の中で毎日選ばれる店です。その地域で1店舗だけ、という形がそのまま強さになります。それも月額3,800円で使えます。</p></section><section><span class="no">03 / FRESH</span><h2>毎日が新鮮な広告を、自分の枠から届ける。</h2><p>また、この3,800円で、その広告枠に、毎日が新鮮な広告を簡単に届けられるようになる。今日の入荷も、特売も、オススメだって、その日の朝にサイトへ掲載できます。</p>\n<p>簡単なサイト作成システムで、もはやSNSを弄るようにサイトを作り上げていけます。</p></section><section><span class="no">04 / VIEW</span><h2>あくまで、1つの視点として。</h2><p>ビジネス視点として考える上での、あくまでも１つの視点としてお伝え出来たらなと思います。</p></section>\n<div class="claim"><h2>先着1店だけ、このURLを引き継げます。</h2>\n<p class="price">ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。</p>\n<p><a class="btn" href="https://dx-taro.com/builder/">じぶんでサイト作成を見る</a> <button type="button" class="dx-contact-open-btn" data-contact-source="maruhachi" data-open-contact>問い合わせする</button></p>\n<p class="note">※ 1つの市町村につき1店だけです。検索順位を保証するものではありません。申し込みだけでは反映されません。仮置きもされませんので、後から申し込んだ方が先に決済された場合、取れない場合がございます。申し込み後に速やかに決済される事をおすすめ致します。</p></div>\n<p><a class="back" href="/maruhachi/">← 八百屋まる八 全国の店舗一覧へ</a></p></main>\n<footer>このページは「じぶんでサイト作成」で作ったページです。<br>運営：Everyone\'s合同会社</footer><div class="dx-contact-modal" id="dxContactModal" data-contact-source="maruhachi" data-contact-store="八百屋まる八" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">商品・配達・贈答のご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>商品・入荷について</option><option>配達・定期配達の相談</option><option>贈答用果物の相談</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="maruhachi" data-close-contact>閉じる</button></div></div></div><script src="/assets/contact-modal.js?v=20261226b"></script></body></html>'


def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/maruhachi/", f"{SITE}/maruhachi/domain-power/", f"{SITE}/maruhachi/business/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/maruhachi/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = seo_common.neighbor_rows(r, 6) or [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = future_common.apply_future(seo_common.enhance_store(store_page(r, neighbors), "maruhachi", r), "maruhachi")
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/maruhachi/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(future_common.apply_future(seo_common.enhance_pref(pref_page(pref, pref_slug, prows), "maruhachi", pref, pref_slug, prows), "maruhachi"))

    os.makedirs(os.path.join(OUT, "business"), exist_ok=True)
    with open(os.path.join(OUT, "business", "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_business(business_page(), "maruhachi"), "maruhachi"))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_index(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)), "maruhachi"), "maruhachi"))

    # sitemap: maruhachi エントリを差し替え
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/maruhachi/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    if "</urlset>" in sm:  # 分割後は tools/build-sitemaps.py で再生成
        sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
