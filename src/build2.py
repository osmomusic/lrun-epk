"""L-Run EPK v2 — cinematic teal/amber design (from user's mockup), real L-Run data only."""
import base64, os
from urllib.parse import quote

def b64(f, mime='image/webp'):
    return f'data:{mime};base64,' + base64.b64encode(open(f, 'rb').read()).decode()

SP = 'https://open.spotify.com/artist/2beNKOi5ETfOsrfHbKo3YP'
SC = 'https://soundcloud.com/lrun2757'
BPA = 'https://www.beatport.com/artist/lrun/1316744'
AM = 'https://music.apple.com/us/artist/l-run/1612271970'
IG = 'https://www.instagram.com/lrun.music/'
YT = '7DukCJCp7_4'
YTU = f'https://www.youtube.com/watch?v={YT}'
RA = 'https://www.reversalagency.com/artists/l-run'
MAIL = 'booking@reversalagency.com'
URL = os.environ.get('URL', 'https://l-run.com/')
S = 'target="_blank" rel="noopener noreferrer"'

P = b64('portrait.webp')
latest = [('c3', 'In the Hour', 'feat. Émilie Rachel', 'https://open.spotify.com/album/3Dh75R6fXQAxl8krRC08wk'),
          ('c4', 'Switching', 'with Rafael Osmo', 'https://open.spotify.com/album/3jfm6xqA2KYuSOYyJfCLFk'),
          ('c5', 'Was It All A Dream', 'with Rafael Osmo &amp; Daniel Wanrooy', 'https://open.spotify.com/album/5wlCUWvCW00USAALdmVUeo')]
top = [('c0', 'Stay Right Here', 'L-Run', 'https://open.spotify.com/track/1vPCWYcMvHEAevSdnYZwcu'),
       ('c1', 'Breathe Again', 'with Sagi Kariv &amp; Eran Danieli', 'https://open.spotify.com/track/2VDn2QrowDozo59IP4QMkv'),
       ('c2', 'Utopia', 'L-Run', 'https://open.spotify.com/track/2UhkL3rYD5uXXNmgr3ce4Y')]

ICON = {
 'spotify': '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm4.6 14.4a.6.6 0 0 1-.9.2c-2.4-1.5-5.4-1.8-9-1a.6.6 0 1 1-.3-1.2c3.9-.9 7.3-.5 10 1.1.3.2.4.6.2.9zm1.2-2.7a.8.8 0 0 1-1 .3c-2.7-1.7-6.9-2.2-10.1-1.2a.8.8 0 1 1-.5-1.5c3.7-1.1 8.3-.6 11.4 1.4.4.2.5.7.2 1zm.1-2.8C14.7 9 9.4 8.8 6.3 9.7a.9.9 0 1 1-.5-1.8c3.5-1.1 9.4-.9 13.1 1.3a.9.9 0 0 1-.9 1.6z"/>',
 'youtube': '<path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8c1.6.4 7.8.4 7.8.4s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15V9l5.2 3z"/>',
 'soundcloud': '<path d="M1 14.5h1v3H1zm2-1.5h1v4.5H3zm2-1h1v5.5H5zm2-1.5h1v7H7zm2-1h1v8H9zm2-1.5c.6-.3 1.3-.5 2-.5a5 5 0 0 1 5 4.3 3 3 0 1 1 .5 5.7H11z"/>',
 'instagram': '<path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM16.8 2H7.2A5.2 5.2 0 0 0 2 7.2v9.6C2 19.7 4.3 22 7.2 22h9.6c2.9 0 5.2-2.3 5.2-5.2V7.2C22 4.3 19.7 2 16.8 2zm3.4 14.8a3.4 3.4 0 0 1-3.4 3.4H7.2a3.4 3.4 0 0 1-3.4-3.4V7.2a3.4 3.4 0 0 1 3.4-3.4h9.6a3.4 3.4 0 0 1 3.4 3.4z"/>',
 'apple': '<path d="M18 3v12.2a3 3 0 1 1-1.6-2.6V7.2L9.6 8.6v8.6A3 3 0 1 1 8 14.6V5.4z"/>',
 'beatport': '<path d="M9 3h2.4v7.3a5.6 5.6 0 1 1-2.4 4.6zm4.8 8.4a3.4 3.4 0 1 0 0 6.9 3.4 3.4 0 0 0 0-6.9z"/>',
}
def ic(n, cls='i'):
    return f'<svg class="{cls} ic-{n}" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">{ICON[n]}</svg>'
socials = [('spotify', 'Spotify', SP), ('youtube', 'YouTube', YTU), ('soundcloud', 'SoundCloud', SC), ('instagram', 'Instagram', IG), ('apple', 'Apple Music', AM), ('beatport', 'Beatport', BPA)]

PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 8l6 4-6 4z" fill="currentColor"/></svg>'

def rel(c, t, by, u, tag):
    return (f'<article class="rel"><a class="cv" href="{u}" {S} aria-label="Play {t} on Spotify"><img src="{b64(c + ".webp")}" alt="{t} cover artwork" width="400" height="400" loading="lazy"></a>'
            f'<div class="rm"><div><h3>{t}</h3><p>{tag}</p><p class="by">{by}</p></div><a class="pl" href="{u}" {S} aria-label="Play {t}">{PLAY}</a></div></article>')

# stage illustration (beams + crowd) used in About and Booking cards
crowd = ''.join(f'<ellipse cx="{x}" cy="{300 - (x * 7 % 23)}" rx="{14 + x % 9}" ry="{30 + x % 13}"/>' for x in range(0, 600, 22))
hands = ''.join(f'<path d="M{x} {262 - (x * 3 % 19)} l{-6 + x % 5} -{38 + x % 21} l6 -4 l{4 + x % 3} {40 + x % 17}z"/>' for x in range(15, 600, 41))
STAGE = f'''<svg class="stage" viewBox="0 0 600 340" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>
<radialGradient id="sg" cx="50%" cy="38%" r="60%"><stop offset="0" stop-color="#2a8c8f" stop-opacity=".55"/><stop offset=".55" stop-color="#0c2d31" stop-opacity=".5"/><stop offset="1" stop-color="#050b0d" stop-opacity="0"/></radialGradient>
<linearGradient id="bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bff6f2" stop-opacity=".9"/><stop offset="1" stop-color="#46c6c0" stop-opacity="0"/></linearGradient>
<linearGradient id="arc" x1="0" x2="1"><stop offset="0" stop-color="#f2b630" stop-opacity="0"/><stop offset=".5" stop-color="#ffd27a"/><stop offset="1" stop-color="#5fd4cc" stop-opacity=".2"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="#f2a93b" stop-opacity=".55"/><stop offset="1" stop-color="#f2a93b" stop-opacity="0"/></radialGradient></defs>
<rect width="600" height="340" fill="url(#sg)"/><path d="M120 190 A180 180 0 0 1 480 190" fill="none" stroke="url(#arc)" stroke-width="3"/>
<g fill="url(#bm)" opacity=".75"><path d="M300 120 L210 340 H238z"/><path d="M300 120 L362 340 H390z"/><path d="M300 120 L120 340 H140z" opacity=".5"/><path d="M300 120 L470 340 H492z" opacity=".5"/></g>
<circle cx="300" cy="120" r="7" fill="#e9fffd"/><rect y="200" width="600" height="140" fill="url(#glow)"/>
<g fill="#03080a">{crowd}{hands}<rect y="300" width="600" height="40"/></g></svg>'''

css = r'''
@font-face{font-family:'Orbitron';font-weight:800;font-display:swap;src:url(''' + b64('orbitron-800.woff2', 'font/woff2') + r''') format('woff2')}
:root{--bg:#050b0d;--bg2:#08151a;--ink:#f4ecdb;--mut:#a9bcbc;--teal:#5fd4cc;--teal2:#1b5d62;--amb:#f2b630;--line:rgba(95,212,204,.22);--disp:'Orbitron',Arial Black,sans-serif;color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{overflow-x:clip;scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Manrope,"Segoe UI",Arial,sans-serif;overflow-x:clip}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
.wrap{max-width:1360px;margin:0 auto;padding:0 clamp(16px,4vw,56px)}
.lab{font:700 12px/1.4 Manrope,Arial,sans-serif;letter-spacing:.34em;text-transform:uppercase;color:var(--amb)}
.lab.t{color:var(--teal)}
h1,h2,h3{font-family:var(--disp);font-weight:800;margin:0;letter-spacing:.06em}
h2{font-size:clamp(18px,2vw,22px);letter-spacing:.16em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:12px 24px;border-radius:10px;font:800 13px/1 Manrope,Arial,sans-serif;letter-spacing:.14em;text-transform:uppercase;border:1.5px solid var(--teal);color:var(--ink);background:rgba(5,11,13,.35);transition:transform .2s,box-shadow .2s,background .2s;cursor:pointer}
.btn:hover,.btn:focus-visible{transform:translateY(-2px);box-shadow:0 0 0 1px var(--teal),0 10px 30px rgba(95,212,204,.2)}
.btn.am{background:var(--amb);border-color:var(--amb);color:#111}.btn.am:hover{box-shadow:0 10px 30px rgba(242,182,48,.35)}
.btn svg{width:18px;height:18px}
.more{font:800 11px/1 Manrope,Arial,sans-serif;letter-spacing:.3em;text-transform:uppercase;color:var(--amb);padding:10px 0;border-bottom:1px solid currentColor;white-space:nowrap}
:focus-visible{outline:2px solid var(--amb);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
'''

page_css = r'''
/* header */
header{position:fixed;inset:0 0 auto;z-index:50;background:linear-gradient(rgba(5,11,13,.92),rgba(5,11,13,.7));backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;gap:22px;height:68px}
.logo{font:800 24px/1 var(--disp);letter-spacing:.04em}
.tag{font-size:11px;letter-spacing:.38em;color:var(--mut);padding-left:22px;border-left:1px solid var(--line);white-space:nowrap}
header nav{display:flex;gap:clamp(14px,2.2vw,34px);margin-left:auto;align-items:center}
header nav a{font:800 13px/1 Manrope,Arial,sans-serif;letter-spacing:.16em;text-transform:uppercase;padding:24px 0 20px;border-bottom:2px solid transparent}
header nav a:hover,header nav a.on{border-color:var(--amb)}
header .btn{min-height:40px;padding:10px 16px;border-color:var(--amb);color:var(--amb);font-size:12px}
.burger{display:none;margin-left:auto;background:none;border:1px solid var(--line);color:var(--ink);border-radius:8px;min-height:44px;padding:0 14px;font:800 12px Manrope,sans-serif;letter-spacing:.2em}
@media(max-width:1100px){.tag{display:none}}
@media(max-width:900px){.burger{display:block}header nav{display:none;position:absolute;top:68px;left:0;right:0;flex-direction:column;gap:0;background:rgba(5,11,13,.98);border-bottom:1px solid var(--line);padding:8px 0}header nav.open{display:flex}header nav a{padding:16px 0;width:100%;text-align:center}header .wrap>.btn{display:none}}

/* hero */
.hero{position:relative;min-height:min(100svh,880px);padding-top:68px;overflow:hidden;isolation:isolate;border-bottom:1px solid var(--line);
background:radial-gradient(60% 70% at 72% 45%,#14474c 0%,#0a262b 35%,transparent 70%),radial-gradient(45% 50% at 20% 85%,rgba(27,93,98,.55),transparent 70%),radial-gradient(40% 40% at 95% 10%,rgba(95,212,204,.18),transparent 70%),var(--bg)}
.smoke{position:absolute;inset:-10%;z-index:-2;background:radial-gradient(30% 22% at 30% 60%,rgba(169,226,222,.10),transparent 70%),radial-gradient(28% 20% at 60% 25%,rgba(169,226,222,.12),transparent 70%),radial-gradient(35% 25% at 88% 70%,rgba(169,226,222,.08),transparent 70%);filter:blur(18px);animation:drift 26s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate3d(3%,-2%,0) scale(1.06)}}
.beam{position:absolute;z-index:-1;width:14px;top:12%;height:58%;background:linear-gradient(transparent,rgba(95,212,204,.85),transparent);filter:blur(3px);opacity:.75;animation:pulse 5s ease-in-out infinite}
.beam.b1{left:42%;top:52%;height:30%;width:8px}.beam.b2{right:13%;animation-delay:1.5s}
@keyframes pulse{50%{opacity:.35}}
.ring{position:absolute;z-index:-1;width:min(70vw,820px);aspect-ratio:1;right:-6%;top:12%;border-radius:50%;border:1.5px solid transparent;background:conic-gradient(from 210deg,transparent 0 55%,rgba(95,212,204,.65) 70%,rgba(242,182,48,.55) 80%,transparent 92%) border-box;-webkit-mask:linear-gradient(#000 0 0) padding-box exclude,linear-gradient(#000 0 0) border-box;mask:linear-gradient(#000 0 0) padding-box exclude,linear-gradient(#000 0 0) border-box}
.face{position:absolute;z-index:-1;right:2%;bottom:0;height:calc(100% - 68px);aspect-ratio:1;max-width:62%;mix-blend-mode:screen}
.face img{width:100%;height:100%;object-fit:cover;object-position:center 20%;filter:grayscale(1) contrast(1.18) brightness(1.05);-webkit-mask:radial-gradient(58% 62% at 52% 42%,#000 55%,transparent 100%);mask:radial-gradient(58% 62% at 52% 42%,#000 55%,transparent 100%)}
.hc{display:flex;flex-direction:column;justify-content:center;min-height:calc(min(100svh,880px) - 68px);padding-block:48px 36px;max-width:720px}
.hc h1{font-size:clamp(64px,10.5vw,150px);line-height:.95;letter-spacing:.01em;margin:22px 0 18px;text-shadow:0 10px 60px rgba(0,0,0,.6)}
.hc h1 i{display:inline-block;width:.16em;height:.16em;background:var(--amb);margin-left:.04em;vertical-align:baseline;font-style:normal}
.hc .intro{font-size:clamp(22px,2.4vw,32px);line-height:1.3;font-weight:300;letter-spacing:.03em;margin:30px 0 34px;max-width:560px}
.acts{display:flex;flex-wrap:wrap;gap:16px}
.now{display:flex;align-items:center;gap:18px;margin-top:44px;font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--mut)}
.now b{color:var(--amb);font-weight:700}
.wave{display:flex;align-items:center;gap:3px;height:28px}.wave span{width:2px;background:var(--teal);border-radius:2px;animation:wv 1.1s ease-in-out infinite alternate}
@keyframes wv{from{transform:scaleY(.25)}}
.soc{position:absolute;right:clamp(14px,2.4vw,40px);top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:6px}
.soc a{display:grid;place-items:center;transition:transform .2s,filter .2s}
.i{width:23px;height:23px}
.ic-spotify{color:#1DB954}.ic-youtube{color:#FF0000}.ic-soundcloud{color:#FF5500}.ic-instagram{fill:url(#igg)}.ic-apple{color:#FA243C}.ic-beatport{color:#01FF95}
.soc a{width:51px;height:51px;opacity:1}.soc a:hover,footer .s a:hover{transform:scale(1.15);filter:drop-shadow(0 0 8px currentColor)}footer .s a{width:51px;height:51px}
.motto{position:absolute;right:clamp(16px,4vw,56px);bottom:26px;font-size:11px;letter-spacing:.36em;color:var(--mut);padding-bottom:10px;border-bottom:1px solid var(--line)}
@media(max-width:900px){.hero{min-height:0}.face{position:relative;right:auto;max-width:none;width:min(100%,520px);height:auto;margin:0 auto -60px;order:-1}.hc{min-height:0;padding-top:0}.hero .wrap{display:flex;flex-direction:column}.soc{position:static;transform:none;flex-direction:row;flex-wrap:wrap;justify-content:center;margin:26px 0 0}.motto{position:static;display:block;text-align:center;margin:18px auto 26px;border:0;letter-spacing:.2em;font-size:10px}.ring{width:120vw;right:-40vw;top:4%}.beam.b2{right:4%}.now{flex-wrap:wrap;gap:10px 16px}}

/* sections */
.row{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:0;border-bottom:1px solid var(--line)}
.row>section{padding:44px clamp(16px,3vw,48px) 48px}
.row>section+section{border-left:1px solid var(--line)}
.sh{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-bottom:28px}.sh hr{flex:1;border:0;border-top:1px solid var(--line);margin:0}
.rels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.rels.four{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 22px;width:85%}
.cv{display:block;border:1px solid var(--line);border-radius:4px;overflow:hidden;aspect-ratio:1;background:#081417}
.cv img{width:100%;height:100%;object-fit:cover;transition:transform .5s}.rel:hover .cv img{transform:scale(1.05)}
.rm{display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-top:14px}
.rm h3{font-size:13px;letter-spacing:.12em;text-transform:uppercase;line-height:1.35}
.rm p{margin:4px 0 0;font-size:11px;letter-spacing:.26em;text-transform:uppercase;color:var(--mut)}
.rm p.by{letter-spacing:.04em;text-transform:none;font-size:13px;color:var(--teal)}
.pl{flex:none;display:grid;place-items:center;width:44px;height:44px;margin:-6px -6px 0 0;color:var(--amb)}.pl svg{width:30px;height:30px;transition:transform .2s}.pl:hover svg{transform:scale(1.15)}
.sub{margin:38px 0 20px}
.about{display:block;max-width:640px}
.about p{margin:0 0 16px;font-size:16px;color:#dfe7e4}
.about em{color:var(--ink)}
.shot{border-radius:6px;overflow:hidden;border:1px solid var(--line);aspect-ratio:1/1.05;background:#071316}
.stage{display:block;width:100%;height:100%;overflow:hidden}.a11y-fab{bottom:14px!important}
.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;margin-top:26px;background:var(--line);border:1px solid var(--line);border-radius:8px;overflow:hidden}
.facts div{background:var(--bg);padding:16px 18px}.facts b{display:block;font:800 26px/1.1 var(--disp);color:var(--ink)}.facts span{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--mut)}
.labels{margin-top:22px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--mut);line-height:2}
.labels b{color:var(--amb);font-weight:700}
@media(max-width:1000px){.row{grid-template-columns:1fr}.row>section+section{border-left:0;border-top:1px solid var(--line)}}
@media(max-width:620px){.rels{grid-template-columns:repeat(2,minmax(0,1fr))}.about{grid-template-columns:1fr}.shot{aspect-ratio:16/10}}

/* live list (shows-style rows) */
.list{border-top:1px solid var(--line)}
.li{display:grid;grid-template-columns:70px minmax(0,1fr) auto 44px;align-items:center;gap:20px;padding:16px 4px;border-bottom:1px solid var(--line);transition:background .2s}
.li:hover{background:rgba(95,212,204,.05)}
.li .d{font:800 24px/1 var(--disp);text-align:center;padding-right:18px;border-right:1px solid var(--line)}.li .d small{display:block;font:600 11px/1.6 Manrope,sans-serif;letter-spacing:.2em;color:var(--mut)}
.li h3{font:800 15px/1.3 Manrope,Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase}
.li p{margin:4px 0 0;font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:var(--teal)}
.pill{font-size:11px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;padding:5px 14px;border:1.5px solid var(--teal);border-radius:20px;color:var(--teal);white-space:nowrap}.pill.am{border-color:var(--amb);color:var(--amb)}
.li .ar{font-size:22px;text-align:center;color:var(--ink)}
@media(max-width:560px){.li{grid-template-columns:56px minmax(0,1fr) 28px;gap:14px}.li .pill{display:none}.li .d{font-size:20px;padding-right:12px}}

/* book card */
.book{position:relative;overflow:hidden;border:1px solid var(--line);border-radius:14px;padding:clamp(26px,3vw,40px);min-height:100%;isolation:isolate;background:linear-gradient(100deg,rgba(5,11,13,.97) 0%,rgba(5,11,13,.8) 45%,rgba(5,11,13,.2) 100%),var(--bg2)}
.book .stage{position:absolute;inset:0;z-index:-1;height:100%}
.book h2{font-size:clamp(26px,3.4vw,40px);letter-spacing:.06em}
.book>p{font-size:18px;max-width:420px;margin:14px 0 26px;color:#e6ece9}
.bmail{display:block;margin-top:18px;font-size:14px;color:var(--mut)}.bmail a{color:var(--ink);border-bottom:1px solid var(--amb)}

/* media */
.media{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;align-items:stretch}@media(max-width:800px){.media{grid-template-columns:1fr}}.spot.sp iframe{min-height:450px;background:#121212}.spot.sc{background:#121212}.spot.sc iframe{background:#fff;filter:invert(.93) hue-rotate(180deg)}
.vid{position:relative;aspect-ratio:16/9;border-radius:10px;overflow:hidden;border:1px solid var(--line);background:#000}
.vid iframe,.vid button{position:absolute;inset:0;width:100%;height:100%;border:0}
.vid button{cursor:pointer;padding:0;background:radial-gradient(70% 90% at 60% 40%,#14474c,#050b0d);color:var(--ink)}
.vid button img.pf{position:absolute;right:0;top:0;height:100%;width:auto;filter:grayscale(1) contrast(1.15);mix-blend-mode:screen;-webkit-mask:radial-gradient(60% 70% at 55% 40%,#000 50%,transparent 100%);mask:radial-gradient(60% 70% at 55% 40%,#000 50%,transparent 100%)}
.vid .big{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px;border-radius:50%;background:var(--amb);display:grid;place-items:center;box-shadow:0 0 0 12px rgba(242,182,48,.2);transition:transform .2s}
.vid button:hover .big{transform:scale(1.08)}.vid .big:after{content:"";border-style:solid;border-width:15px 0 15px 25px;border-color:transparent transparent transparent #111;margin-left:6px}
.vid .cap{position:absolute;left:22px;bottom:18px;text-align:left;font-size:12px;letter-spacing:.3em;text-transform:uppercase}
.spot{border-radius:12px;overflow:hidden;border:1px solid var(--line);min-height:352px;background:#081417;display:flex;flex-direction:column}
.spot iframe{flex:1;width:100%;min-height:450px;border:0;background:#081417}.sclink{padding:12px 16px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--amb);border-top:1px solid var(--line)}
@media(max-width:900px){.media{grid-template-columns:1fr}}


.bali{position:relative;padding:64px 0;border-bottom:1px solid var(--line);background:radial-gradient(50% 80% at 75% 50%,rgba(27,93,98,.45),transparent 70%),linear-gradient(180deg,#071417,var(--bg))}
.bg{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr);gap:clamp(28px,4vw,64px);align-items:center}
.bh{font-size:clamp(40px,5.4vw,76px);line-height:1;letter-spacing:.03em;margin:18px 0 16px}.bh i{display:inline-block;width:.16em;height:.16em;background:var(--amb);margin-left:.06em}
.bp{font-size:18px;line-height:1.6;color:#dfe7e4;margin:22px 0 30px;max-width:460px}
.bali .vid{border-radius:16px;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(95,212,204,.25),0 0 60px rgba(95,212,204,.12)}
.vid .th{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;filter:saturate(.9) contrast(1.05)}
.vid button:after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(5,11,13,.75),transparent 45%)}
.vid .big,.vid .cap{z-index:2}
@media(max-width:900px){.bg{grid-template-columns:1fr}.bali .vid{order:-1}.bali{padding:44px 0}}

/* inquiry */
.inq{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.inq label{display:flex;flex-direction:column;gap:6px;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--mut)}
.inq .w{grid-column:1/-1}
.inq input,.inq textarea{font:16px/1.4 Manrope,Arial,sans-serif;color:var(--ink);background:rgba(255,255,255,.035);border:1px solid var(--line);border-radius:8px;padding:12px 14px;letter-spacing:0;text-transform:none}
.inq textarea{min-height:96px;resize:vertical}
.inq .ft{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;gap:14px 26px}
.inq .ft p{margin:0;font-size:13px;color:var(--mut)}
@media(max-width:800px){.inq{grid-template-columns:1fr 1fr}}@media(max-width:480px){.inq{grid-template-columns:1fr}}
.share{display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:26px;font-size:13px;color:var(--mut);align-items:center}
.share a,.share button{color:var(--ink);background:none;border:0;padding:8px 0;font:inherit;cursor:pointer;border-bottom:1px solid var(--line)}
.share a:hover,.share button:hover{color:var(--teal)}

footer{padding:34px 0 40px}
footer .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:18px 30px;justify-content:space-between}
footer .s{display:flex;gap:4px}footer .s a{display:grid;place-items:center;transition:transform .2s}
footer p{margin:0;font-size:13px;color:var(--mut)}footer p a{color:var(--ink);border-bottom:1px solid currentColor}

/* reveal */
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s ease,transform .8s ease}.rv.in{opacity:1;transform:none}
html.a11y-motion .rv{opacity:1;transform:none}
@media print{header,.soc,.smoke,.beam,.ring,.inq,.share,.vid,.spot,.a11y-fab,.burger{display:none!important}.rv{opacity:1;transform:none}body{background:#050b0d;-webkit-print-color-adjust:exact;print-color-adjust:exact}.hero{min-height:0}}
'''

def li(d, s_, h, p, pill, am, href):
    return f'<a class="li" href="{href}" {S if href.startswith("http") else ""}><div class="d">{d}<small>{s_}</small></div><div><h3>{h}</h3><p>{p}</p></div><span class="pill{" am" if am else ""}">{pill}</span><span class="ar" aria-hidden="true">→</span></a>'

rows = ''.join([
    li('ID', 'Bali', 'Bali, Indonesia', 'Live DJ set · video', 'Live set', True, '#bali'),
    li('01', 'Collab', 'Rafael Osmo', 'Switching · After the Dream', 'Collab', False, 'https://open.spotify.com/album/3jfm6xqA2KYuSOYyJfCLFk'),
    li('02', 'Collab', 'Sagi Kariv &amp; Eran Danieli', 'Breathe Again · Sirup Music', 'Collab', False, 'https://open.spotify.com/track/2VDn2QrowDozo59IP4QMkv'),
    li('03', 'Collab', 'Émilie Rachel', 'In the Hour · vocals', 'Collab', False, 'https://open.spotify.com/album/3Dh75R6fXQAxl8krRC08wk'),
])

share = quote(URL, safe='')
title = 'L-Run | Trance &amp; Melodic Techno DJ &amp; Producer – Official Site'
desc = 'Official site of L-Run, Trance &amp; Melodic Techno DJ and producer. Listen to Utopia, Switching, Stay Right Here and Breathe Again, watch the live set from Bali and book L-Run via Reversal Agency.'
search = 'One-page electronic press kit for a trance and melodic techno DJ and producer: hero with portrait, latest and top releases with cover art, short bio, live set video, Spotify player, collaborations and a booking inquiry form. Cinematic dark teal layout with smoky light beams, amber accents and wide futuristic headlines. Also called an EPK or artist landing page.'

html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="claude:search" content="{search}">
<meta name="description" content="{desc}"><meta name="theme-color" content="#050b0d"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{URL}assets/og.jpg"><meta property="og:image:width" content="1000"><meta property="og:image:height" content="1000"><meta property="og:image:alt" content="L-Run, Trance &amp; Melodic Techno DJ"><meta property="og:site_name" content="L-Run"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{URL}assets/og.jpg"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="author" content="L-Run"><link rel="icon" href="{URL}assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{URL}assets/apple-touch-icon.png"><meta property="og:url" content="{URL}"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{URL}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;600;700;800&amp;display=swap" rel="stylesheet">
<script type="application/ld+json">{{"@context": "https://schema.org", "@graph": [{{"@type": "WebSite", "@id": "{URL}#website", "url": "{URL}", "name": "L-Run – Official Site", "inLanguage": "en"}}, {{"@type": "MusicGroup", "@id": "{URL}#artist", "name": "L-Run", "alternateName": ["LRun", "L Run"], "url": "{URL}", "image": "{URL}assets/og.jpg", "genre": ["Trance", "Melodic Techno", "Progressive House"], "foundingDate": "2020", "description": "L-Run is a Trance & Melodic Techno DJ and producer with releases on Black Hole Recordings, Sirup Music, Create Music, Reversal Sound and Osmo Music.", "sameAs": ["{SP}", "{SC}", "{BPA}", "{AM}", "{IG}", "https://www.youtube.com/watch?v=7DukCJCp7_4", "{RA}"], "track": [{{"@type": "MusicRecording", "name": "Utopia", "url": "https://open.spotify.com/track/2UhkL3rYD5uXXNmgr3ce4Y"}}, {{"@type": "MusicRecording", "name": "Switching", "byArtist": ["Rafael Osmo", "L-Run"], "url": "https://open.spotify.com/album/3jfm6xqA2KYuSOYyJfCLFk"}}, {{"@type": "MusicRecording", "name": "Stay Right Here", "url": "https://open.spotify.com/track/1vPCWYcMvHEAevSdnYZwcu"}}, {{"@type": "MusicRecording", "name": "Breathe Again", "url": "https://open.spotify.com/track/2VDn2QrowDozo59IP4QMkv"}}], "contactPoint": {{"@type": "ContactPoint", "contactType": "booking", "email": "booking@reversalagency.com"}}}}, {{"@type": "VideoObject", "name": "L-Run – Live DJ set in Bali", "description": "L-Run live DJ set recorded in Bali, Indonesia.", "thumbnailUrl": "https://i.ytimg.com/vi/7DukCJCp7_4/maxresdefault.jpg", "embedUrl": "https://www.youtube.com/embed/7DukCJCp7_4", "contentUrl": "https://www.youtube.com/watch?v=7DukCJCp7_4"}}]}}</script>
<style>{css}</style></head><body>
<style>{page_css}</style><svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/><stop offset=".6" stop-color="#D62976"/><stop offset=".85" stop-color="#962FBF"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs></svg>
<header><div class="wrap"><a class="logo" href="#home">L-RUN</a><span class="tag">ARTIST / PRODUCER / DJ</span><button class="burger" aria-expanded="false" aria-controls="nav">MENU</button><nav id="nav" aria-label="Main navigation"><a class="on" href="#home">Home</a><a href="#music">Music</a><a href="#about">About</a><a href="#bali">Live</a><a href="#media">Media</a></nav><a class="btn" href="#booking">Booking / Contact ↗</a></div></header>
<main id="home">
<section class="hero"><div class="smoke"></div><div class="ring"></div><div class="beam b1"></div><div class="beam b2"></div>
<div class="wrap"><div class="face"><img src="{P}" alt="L-Run — black-and-white portrait" width="1000" height="1000" fetchpriority="high"></div>
<div class="hc"><p class="lab">DJ &nbsp;/&nbsp; Producer</p><h1>L-RUN<i></i></h1><p class="lab t">Trance &nbsp;&amp;&nbsp; Melodic Techno</p>
<p class="intro">Where melody meets emotion, and every beat tells a story.</p>
<div class="acts"><a class="btn am" href="#music"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4l13 8-13 8z"/></svg>Listen now</a><a class="btn" href="#booking"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>Book a show</a></div>
<a class="now" href="https://open.spotify.com/track/2UhkL3rYD5uXXNmgr3ce4Y" {S}><span class="wave" aria-hidden="true">{''.join(f'<span style="height:{h}px;animation-delay:{i*.07:.2f}s"></span>' for i,h in enumerate([5,8,12,9,16,22,14,26,18,11,7,13,6,4,3]))}</span>Latest release — <b>“Utopia”</b> ▸</a></div></div>
<div class="soc">{''.join(f'<a href="{u}" {S} aria-label="{n}">{ic(k)}</a>' for k,n,u in socials)}</div>
<div class="motto">DRIVEN BY MELODY · DEFINED BY EMOTION</div></section>
<section id="bali" class="bali rv"><div class="wrap bg"><div class="bt"><p class="lab">Featured · Live set</p><h2 class="bh">LIVE IN<br>BALI<i></i></h2><p class="lab t">Bali, Indonesia</p><p class="bp">L-Run’s signature sound, recorded live against one of the world’s most captivating tropical destinations — deep melodic atmospheres rising into euphoric trance.</p><div class="acts"><button type="button" class="btn am" data-play>▶&nbsp; Play the set</button><a class="btn" href="{YTU}" {S}>YouTube ↗</a></div></div>
<div class="vid"><button type="button" data-yt="{YT}" aria-label="Play the Bali live set"><img class="th" src="https://i.ytimg.com/vi/{YT}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy" onerror="this.remove()"><img class="pf" src="{P}" alt="" width="1000" height="1000" loading="lazy"><span class="big" aria-hidden="true"></span><span class="cap">L-Run · Live DJ set · Bali</span></button></div></div></section>

<div class="row">
<section id="music" class="rv"><div class="sh"><h2>Latest releases</h2><hr></div>
<div class="rels four">{''.join(rel(c,t,by,u,'Release') for c,t,by,u in [top[2], latest[1], top[0], top[1]])}</div></section>
<section id="about" class="rv"><div class="sh"><h2>About L-Run</h2><hr></div><div class="about"><div>
<p>L-Run blends the emotional depth of melodic techno, the hypnotic energy of progressive and the uplifting spirit of trance into one distinctive sound — atmospheric soundscapes, driving basslines and powerful melodies.</p>
<p>His catalogue includes <em>Utopia</em>, <em>Stay Right Here</em>, <em>Journey</em>, <em>Dusk</em>, <em>Awareness</em> and <em>Recalculation</em>. Behind the decks he moves between deep melodic atmospheres and euphoric trance moments.</p>
</div></div>
<p class="labels">Released on <b>Black Hole Recordings</b> · <b>Sirup Music</b> · <b>Create Music</b> · <b>Reversal Sound</b> · <b>Osmo Music</b></p></section></div>

<section id="media" class="wrap rv" style="padding-block:54px;border-bottom:1px solid var(--line)"><div class="sh"><h2>Media</h2><hr></div>
<div class="media one"><div class="spot sp"><iframe title="L-Run on Spotify — all tracks" src="https://open.spotify.com/embed/artist/2beNKOi5ETfOsrfHbKo3YP?utm_source=generator&amp;theme=0" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe><a class="sclink" href="{SP}" {S}>L-Run on Spotify ↗</a></div><div class="spot sc"><iframe title="L-Run on SoundCloud — all tracks" scrolling="no" allow="autoplay" src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/lrun2757&amp;color=%23111111&amp;auto_play=false&amp;hide_related=true&amp;show_comments=false&amp;show_user=true&amp;show_reposts=false&amp;show_teaser=false&amp;visual=false" loading="lazy"></iframe><a class="sclink" href="{SC}" {S}>L-Run on SoundCloud ↗</a></div></div></section>

<section id="booking" class="wrap rv" style="padding-block:54px"><div class="sh"><h2>Booking inquiry</h2><hr></div>
<form id="inquiry" class="inq" aria-label="Booking inquiry"><label>Name<input id="f-name" name="name" autocomplete="name" required></label><label>Email<input id="f-email" name="email" type="email" autocomplete="email" required></label><label>Event date<input id="f-date" name="date" type="date"></label><label>City / venue<input id="f-loc" name="location"></label><label class="w">Details<textarea id="f-det" name="details" placeholder="Event, capacity, set length…"></textarea></label>
<div class="ft"><button class="btn am" type="submit">Send inquiry ↗</button><p>Opens your email app, addressed to {MAIL}.</p></div></form>
<div class="share"><span class="lab t" style="letter-spacing:.3em">Share</span><a href="https://wa.me/?text=L-Run%20EPK%20{share}" {S}>WhatsApp</a><a href="https://t.me/share/url?url={share}&amp;text=L-Run%20EPK" {S}>Telegram</a><a href="https://www.facebook.com/sharer/sharer.php?u={share}" {S}>Facebook</a><a href="https://twitter.com/intent/tweet?url={share}&amp;text=L-Run%20EPK" {S}>X</a><button type="button" id="copy-link">Copy link</button></div></section>
</main>
<footer><div class="wrap"><a class="logo" href="#home">L-RUN</a><div class="s">{''.join(f'<a href="{u}" {S} aria-label="{n}">{ic(k)}</a>' for k,n,u in socials)}</div><p>© 2026 L-Run · Reversal Agency · Developed by <a href="mailto:rafi.osmo@gmail.com">Osmo Softwares</a></p><a class="more" href="#home">Back to top ↑</a></div></footer>
<script>{open('a11y.js').read()}</script>
<script>{{
const b=document.querySelector('.burger'),n=document.getElementById('nav');
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'CLOSE':'MENU'}});
n.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{{n.classList.remove('open');b.setAttribute('aria-expanded','false');b.textContent='MENU'}}));
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{rootMargin:'0px 0px -8% 0px'}}):null;
document.querySelectorAll('.rv').forEach(el=>io?io.observe(el):el.classList.add('in'));
const links=[...n.querySelectorAll('a[href^="#"]')].filter(a=>a.getAttribute('href').length>1);
const spy=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}}}}),{{rootMargin:'-45% 0px -50% 0px'}});
['home','bali','music','about','media','booking'].forEach(id=>{{const el=document.getElementById(id);if(el)spy.observe(el)}});
document.addEventListener('click',e=>{{if(e.target.closest('[data-play]')){{const x=document.querySelector('.vid button');if(x)x.click();return}}const v=e.target.closest('.vid button');if(!v)return;const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.yt+'?autoplay=1&rel=0';f.title='L-Run — live set, Bali';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;v.replaceWith(f)}});
document.querySelectorAll('[data-print]').forEach(a=>a.addEventListener('click',e=>{{e.preventDefault();document.querySelectorAll('.rv').forEach(x=>x.classList.add('in'));try{{window.print()}}catch(_){{}}}}));
const f=document.getElementById('inquiry');f.addEventListener('submit',e=>{{e.preventDefault();const d=new FormData(f);
const body='Name: '+d.get('name')+'\\nEmail: '+d.get('email')+'\\nEvent date: '+d.get('date')+'\\nCity / venue: '+d.get('location')+'\\n\\n'+d.get('details');
location.href='mailto:{MAIL}?subject='+encodeURIComponent('L-Run booking inquiry — '+(d.get('location')||''))+'&body='+encodeURIComponent(body)}});
const c=document.getElementById('copy-link');c.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(location.href.split('#')[0]);c.textContent='Link copied ✓';setTimeout(()=>c.textContent='Copy link',2500)}}catch(_){{}}}});
}}</script>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={{}},t={{}},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('#inquiry input,#inquiry textarea').forEach(e=>{{was[e.id]=v(e)}}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{{t[e.target.id]=1;h?.snapshot(()=>({{_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}}))}},true);h?.ready(async d=>{{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{{const e=$(i);if(e&&was[i]===a&&v(e)!==b){{e.value=b}}}})}})</script>
</body></html>'''
os.makedirs('out', exist_ok=True)
open('out/index.html', 'w').write(html)
print('ok', len(html))
