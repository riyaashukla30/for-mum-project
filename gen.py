import base64,re,random,math
from PIL import Image,ImageDraw,ImageFilter
# peony backdrop, painted petal by petal
random.seed(7)
bg=Image.new('RGB',(1400,900),(120,74,78));d=ImageDraw.Draw(bg)
for cx,cy,R in [(120,120,420),(1290,200,460),(1100,860,430),(230,800,400),(700,-80,360),(720,960,330)]:
    for ring in range(9,0,-1):
        r=R*ring/9;n=6+ring
        for k in range(n):
            a=2*math.pi*k/n+ring*.7+random.random()*.3
            x,y=cx+math.cos(a)*r*.55,cy+math.sin(a)*r*.55;s=r*.5
            for j,sh in enumerate((0,14,26)):
                t=s*(1-j*.13)
                col=(min(255,190+(9-ring)*3+sh+random.randint(-8,8)),140+sh+(ring*3),142+sh+(ring*2))
                d.ellipse([x-t,y-t*.82,x+t,y+t*.82],fill=col)
    bg=bg.filter(ImageFilter.GaussianBlur(2.2))
bg.save('images/peony.jpg',quality=72)
def face(f,w,n):
    p=f'/tmp/f/{n}/package/files/{n}-latin-{w}.woff2'
    fam={'bodoni-moda':'Bod','pinyon-script':'Pin'}[n]
    return f"@font-face{{font-family:{fam};font-style:{f};src:url(data:font/woff2;base64,{base64.b64encode(open(p,'rb').read()).decode()})}}"
def fig(n,c,cls=''):
    return f'<figure class="{cls}" data-caption="{c}"><img src="images/{n}.jpg" alt="{c}"></figure>'
old=open('index.html').read()
letter=re.search(r'<div class="paper">.*?</div>',old,re.S)[0]
if 'garden' not in letter:
    letter=letter.replace('<p class="sign">','<p>If hugs were flowers, I’d give you a whole garden. You’re my first home, my forever favourite, and yes, still the best cook in my heart.</p><p class="sign">')
head=old.split('<body>')[0]
head=re.sub(r'<link href="https://fonts[^>]*>','',head)
tail=old[old.index('<div id="box"'):]
petals=re.search(r'<div id="petals".*?</div>',old,re.S)[0]
body=f'''<body>{petals}
<header id="home"><div class="window">
<nav><a href="#dressed">Dressed up</a><a href="#journal">Scrapbook</a><b>For Ma</b><a href="#cover">Her</a><a href="#letter">Letter</a></nav>
<h1>FAVOURITE <i>my</i><span>PERSON</span></h1>
<div class="spread">{fig('portrait','My favourite face in the whole wide world.','tall')}
<div class="mid"><p>The world, through my favourite person. A little archive of moments, memories and everything that makes you, you.</p>
<svg viewBox="0 0 200 200" class="ring" aria-hidden="true"><path id="c" d="M100 100m-76 0a76 76 0 1 1 152 0a76 76 0 1 1-152 0" fill="none"/><text><textPath href="#c" textLength="470">you are my home ✿ you are my home ✿</textPath></text><text x="100" y="118" class="heart">♥</text></svg></div>
{fig('red','Fairy lights tried their best. You still won.','small')}</div></div></header>
<main>
<section id="dressed"><h2>ALL DRESSED UP<i>all heart</i></h2><div class="trio">
{fig('back','Roses in your hair, and the whole party forgot where to look.')}
{fig('smile','That smile? Brighter than every bulb behind you.')}
{fig('pamper','Even queens need a little fussing over.')}
{fig('peach','Soft as peach, sweet as you.')}</div></section>
<section id="journal"><h2>HER<i>through my eyes</i></h2><div class="folder">
{fig('road','You make even an ordinary road look pretty.')}{fig('hills','Little Miss Sunshine, hills and all.')}{fig('water','Too cool. Please send autographs.')}
{fig('together','Quiet moments, shared shoulders.')}{fig('laughter','Warning: may cause uncontrollable giggles.','wide')}
{fig('steps','Sitting close, because close to you is the best seat.')}{fig('winter','My warmest place, even on cold days.')}{fig('rain','Two marshmallows out in the rain.')}{fig('evening','Best date for any evening.')}</div></section>
<section id="cover">{fig('collage','One Ma, three moods, endless grace.')}<div><h2>SIMPLY<i>her</i></h2><p>Some people make ordinary moments feel extraordinary.</p></div>{fig('saree','Simply you, and simply enough.')}</section>
<section id="details"><h2>LITTLE<i>things</i></h2><ul id="notes"></ul></section>
<section id="letter"><h2>FOR YOU<i>with love</i></h2><details><summary><span>♥</span>Break the seal</summary>{letter}</details></section>
</main><footer><i>I love you, Ma</i></footer>
'''
open('index.html','w').write(head+'<body>'+body[6:]+tail)
css=face('normal','400-normal','bodoni-moda')+face('italic','400-italic','bodoni-moda')+face('normal','400-normal','pinyon-script')+'''
:root{color-scheme:light;--cream:#f8f2ec;--blush:#f4d8ce;--rose:#a9606c;--wine:#3b1721;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--cream:#f3e9e2;--blush:#e9c7bd}}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--cream);color:var(--wine);font:17px/1.6 Bod,Didot,serif}
a{color:inherit;text-decoration:none}img{display:block;width:100%}
header{background:url(images/peony.jpg) center/cover;padding:6vh 5vw;min-height:100vh}
.window{background:var(--cream);max-width:1150px;margin:auto;padding:22px 4vw 50px;box-shadow:0 40px 90px #2a0c1488;animation:rise 1.4s ease}
nav{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;font-size:11px;letter-spacing:.2em;text-transform:uppercase}
nav b{font:400 34px Pin,cursive;letter-spacing:0;text-transform:none}
h1,h2{font-weight:400;line-height:.9}
h1{font-size:clamp(2.6rem,8.6vw,8.2rem);margin:4vh 0}h1 span{display:block;text-align:right}
h1 i,h2 i,footer i{font:400 1.05em Pin,cursive;color:var(--rose)}
.spread{display:grid;grid-template-columns:1.2fr 1fr .8fr;gap:4vw;align-items:end}
.mid{text-align:center}.ring{width:min(190px,100%);margin-top:30px;animation:spin 26s linear infinite}
.ring text{fill:var(--wine);font-size:17px;text-transform:uppercase}.ring .heart{font-size:56px;text-anchor:middle;fill:var(--rose)}
@keyframes spin{to{transform:rotate(360deg)}}@keyframes rise{from{opacity:0;transform:translateY(30px)}}
figure[data-caption]{cursor:zoom-in}figure:focus-visible{outline:2px solid var(--rose)}
figure[data-caption]:after{content:attr(data-caption);display:block;text-align:center;font:400 25px/1.2 Pin,cursive;padding-top:12px}
figure img{transition:transform .6s}
section{padding:11vh 5vw}
h2{font-size:clamp(2.8rem,9vw,8rem);text-align:center;margin-bottom:8vh}h2 i{display:block;margin-top:-.2em;position:relative}
#dressed{background:var(--blush)}
.trio{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5vw;max-width:1250px;margin:auto}
.trio figure:nth-child(even){margin-top:9vh}.trio img{aspect-ratio:2/3;object-fit:cover;border-radius:999px 999px 0 0}
.trio figure:hover img{transform:translateY(-10px)}
#journal{background:var(--wine);color:var(--cream)}#journal h2 i{color:var(--blush)}
.folder{position:relative;max-width:1150px;margin:auto;background:#efdcb4;color:var(--wine);border-radius:0 18px 18px 18px;padding:5vw 3vw;columns:3 240px;column-gap:3vw;box-shadow:0 30px 70px #0007}
.folder:before{content:"our memories ♥";position:absolute;bottom:100%;left:0;background:#efdcb4;padding:4px 40px;border-radius:14px 14px 0 0;font:26px Pin,cursive}
.folder figure{break-inside:avoid;position:relative;background:#fff;padding:10px 10px 14px;margin-bottom:5vh;box-shadow:0 12px 24px #3b172133;transform:rotate(-2.5deg);transition:transform .4s}
.folder figure:nth-child(even){transform:rotate(2.5deg)}.folder figure:hover{transform:rotate(0) scale(1.04);z-index:2}
.folder figure:before{content:"";position:absolute;top:-11px;left:36%;width:28%;height:24px;background:#e6aeb0aa;transform:rotate(-3deg)}
#cover{background:var(--blush);display:grid;grid-template-columns:1fr 1fr .9fr;gap:4vw;align-items:center;text-align:center}
#cover h2{margin-bottom:30px;font-size:clamp(3rem,7vw,6.5rem)}#cover figure img{box-shadow:0 25px 50px #3b172140}
#details{text-align:center}#notes{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:28px;max-width:1100px;margin:auto}
#notes li{border:1px solid var(--rose);border-radius:999px;padding:70px 24px;aspect-ratio:3/4;display:flex;flex-direction:column;justify-content:center}
#notes b{font-weight:400;font-size:25px;line-height:1.2;margin-bottom:12px}#notes span{font:24px/1.2 Pin,cursive;color:var(--rose)}
#letter{background:url(images/peony.jpg) center/cover;text-align:center}
#letter h2{background:var(--cream);width:fit-content;max-width:100%;margin:0 auto 6vh;padding:24px 6vw;font-size:clamp(2.4rem,6vw,5rem)}
summary{list-style:none;cursor:pointer;display:inline-block;background:var(--cream);padding:18px 36px;border-radius:99px;font-size:20px}summary span{color:var(--rose);margin-right:10px}
.paper{background:var(--cream);max-width:640px;margin:40px auto 0;padding:7vw 6vw;text-align:left;font-size:20px;box-shadow:0 30px 80px #2a0c1466}
.paper p{margin-bottom:1em}.sign{text-align:right;font:34px Pin,cursive}
footer{text-align:center;padding:10vh 5vw;font-size:clamp(3rem,8vw,6rem)}
#petals{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:10}
#petals i{position:absolute;top:-5%;width:13px;height:17px;border-radius:80% 0 80% 0;background:#d98f99;opacity:.55;animation:fall linear infinite}
@keyframes fall{to{transform:translate(9vw,112vh) rotate(420deg)}}
#box{position:fixed;inset:0;z-index:20;background:#1d0a10f5;color:var(--cream);display:flex;align-items:center;justify-content:center}#box[hidden]{display:none}
#box figure{text-align:center;font:28px Pin,cursive;padding:0 12px}#box img{width:auto;max-width:86vw;max-height:74vh;margin:0 auto 14px}
#box button{position:absolute;background:none;border:0;color:inherit;font:16px Bod,serif;padding:16px;cursor:pointer}
#prev,#next{bottom:env(safe-area-inset-bottom,0px);font-size:42px!important}#prev{left:4vw}#next{right:4vw}#close{top:env(safe-area-inset-top,0px);right:2vw}
@media(max-width:780px){.spread,#cover{grid-template-columns:1fr}.trio{grid-template-columns:1fr 1fr}header{padding:3vh 3vw}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}#petals{display:none}}
'''
open('style.css','w').write(css)
s=open('script.js').read()
s=re.sub(r'const notes = \[.*?\n\];','''const notes = [
  ["Your smile", "My instant mood fixer."],
  ["Your scolding", "Love, just with the volume turned up."],
  ["Your “khana khaya?”", "Three of the sweetest words ever."],
  ["Your hugs", "No charger works faster."]
];''',s,flags=re.S)
open('script.js','w').write(s)
