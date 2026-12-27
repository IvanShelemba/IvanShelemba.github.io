import os,re,html,json,shutil,subprocess,sys
from PIL import Image
from text import *; import civ
H=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(os.environ.get('OUT') or os.path.join(H,'..','' if os.path.basename(H)=='source' else 'out'))
SRC=os.path.join(H,'media') if os.path.isdir(H+'/media') else O+'/assets/img';BASE='https://ivanshelemba.github.io/'
e=lambda t:html.escape(t,quote=True)
SIZE={}
def size(n):
    if n not in SIZE:SIZE[n]=Image.open(f'{SRC}/{n}').size
    return SIZE[n]
I={'copy':'<svg viewBox="0 0 20 20" aria-hidden="true"><rect x="7" y="7" width="9.500" height="9.500" rx="2"/><path d="M13 4.500A1.500 1.500 0 0 0 11.500 3h-7A1.500 1.500 0 0 0 3 4.500v7A1.500 1.500 0 0 0 4.500 13"/></svg>',
'ok':'<svg class="ok" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.500l4 4 8-9"/></svg>',
'arr':'<svg class="arr" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h12M11 5l5 5-5 5"/></svg>','back':'<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M16 10H4M9 5l-5 5 5 5"/></svg>',
'pause':'<svg class="pa" viewBox="0 0 20 20" aria-hidden="true"><path d="M7 4.500v11M13 4.500v11"/></svg><svg class="pl" viewBox="0 0 20 20" aria-hidden="true"><path d="M6 4l10 6-10 6z"/></svg>',
'gh':'<svg class="f" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.580 0 0 3.580 0 8c0 3.540 2.290 6.530 5.470 7.590.4.070.55-.17.55-.38 0-.19-.01-.82-.01-1.490-2.010.37-2.530-.49-2.690-.94-.09-.23-.48-.94-.82-1.130-.28-.15-.68-.52-.01-.53.63-.01 1.080.58 1.230.82.72 1.210 1.870.87 2.330.66.070-.52.28-.87.51-1.070-1.780-.2-3.640-.89-3.640-3.950 0-.87.31-1.590.82-2.150-.08-.2-.36-1.020.08-2.120 0 0 .67-.21 2.200.82.64-.18 1.320-.27 2-.27s1.360.09 2 .27c1.530-1.040 2.200-.82 2.200-.82.44 1.100.16 1.920.08 2.120.51.56.82 1.270.82 2.150 0 3.070-1.870 3.750-3.650 3.950.29.25.54.73.54 1.480 0 1.070-.01 1.930-.01 2.200 0 .21.15.46.55.38A8.010 8.010 0 0 0 16 8c0-4.420-3.580-8-8-8z"/></svg>',
'li':'<svg class="f" viewBox="0 0 16 16" aria-hidden="true"><path d="M2.200 1a1.400 1.400 0 1 0 0 2.800 1.400 1.400 0 0 0 0-2.800zM1 5.400h2.400V15H1zM5.200 5.400h2.300v1.300c.4-.8 1.400-1.500 2.800-1.500 2.900 0 3.500 1.900 3.500 4.400V15h-2.400v-4.700c0-1.200 0-2.700-1.700-2.700s-2 1.300-2 2.600V15H5.200z"/></svg>'}
class P:
    """One page in one language. path '' is the home page."""
    def __init__(s,l,path):s.l=l;s.k=0 if l=='uk' else 1;s.path=path;s.up='../'*((l=='uk')+(path.count('/')+1 if path else 0))
    def t(s,*a):return (a[0] if len(a)==1 else a)[s.k]
    def u(s,p,l=None):return f"{s.up}{'uk/' if (l or s.l)=='uk' else ''}{p+'/' if p else ''}index.html"
    def a(s,f):return s.up+'assets/'+f
    def im(s,n,alt='',lazy=True,cls='',f=None):
        f=f or n+'.webp';w,h=size(f);return f'<img src="{s.a("img/"+f)}" width="{w}" height="{h}" alt="{e(alt)}"{f" class={cls}" if cls else ""}{" loading=lazy" if lazy else " fetchpriority=high"} decoding=async>'
    def fig(s,n,cls=''):
        c,al=PIC[n];return f'<figure class="{cls}"><a class="zoom" href="{s.a("img/"+n+".webp")}">{s.im(n,s.t(al))}</a><figcaption>{s.t(c)}</figcaption></figure>'
    def btn(s,p,txt,cls=''):return f'<a class="btn {cls}" href="{s.u(p)}">{txt}{I["arr"]}</a>'
    def copy(s):return f'<button class="btn copy" type="button" data-copy="{MAIL}" data-done="{s.t("Скопійовано","Copied")}" hidden>{I["copy"]}{I["ok"]}<span aria-live="polite">{s.t("Копіювати","Copy")}</span></button>'
    def lang(s):
        o='en' if s.l=='uk' else 'uk';return f'<a class="lang" href="{s.u(s.path,o)}" lang="{o}" hreflang="{o}">{"English" if o=="en" else "Українська"}</a>'
    def foot(s,cls='',legal=None):
        t=s.t;L=legal or [('legal',('Юридичні документи','Legal'))]
        return f'''<footer class="foot {cls}"><div class="mailbox"><p>{t('Написати мені','Get in touch')}</p><div class="mrow"><a class="addr" href="mailto:{MAIL}">{MAIL}</a>{s.copy()}</div></div>
<div class="soc"><a class="btn" href="{GH}">{I['gh']}GitHub</a><a class="btn" href="{LI}">{I['li']}LinkedIn</a></div>
<div class="low"><span>© 2026 {t(NAME)}</span>{''.join(f'<a href="{s.u(p)}">{t(n)}</a>' for p,n in L)}{s.lang()}</div></footer>'''
def photo():
    for x in('webp','jpg','jpeg','png'):
        if os.path.exists(f'{H}/photo.{x}'):return 'photo.'+x
ALL=[]
def emit(s,title,desc,css,body,ld=None,share='home',js='site',bodycls='',index=True):
    url=lambda l:BASE+('uk/' if l=='uk' else '')+(s.path+'/' if s.path else '')
    sh=f'{BASE}assets/share/{share}-{s.l}.jpg'
    d=os.path.join(O,'uk' if s.l=='uk' else '',s.path);os.makedirs(d,exist_ok=True)
    if s.l=='en':ALL.append(s.path)
    ldj=f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>\n' if ld else ''
    open(d+'/index.html','w',encoding='utf-8',newline='\n').write(f'''<!doctype html>
<html lang="{s.l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(s.l)}">
<link rel="alternate" hreflang="en" href="{url('en')}">
<link rel="alternate" hreflang="uk" href="{url('uk')}">
<link rel="alternate" hreflang="x-default" href="{url('en')}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(s.l)}">
<meta property="og:image" content="{sh}">
<meta property="og:locale" content="{'uk_UA' if s.l=='uk' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="{dict(main='#15181c',game='#14110e',shade='#1a1917')[css]}">
<link rel="icon" href="{s.a('icon.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{s.a(css+'.css')}">
{ldj}<script>document.documentElement.classList.add('js')</script>
</head>
<body class="{bodycls}">
<a class="skip" href="#main">{s.t('До змісту','Skip to content')}</a>
{body}
<script src="{s.a(js+'.js')}" defer></script>
</body>
</html>
''')
PERSON=lambda s:{"@type":"Person","@id":BASE+"#ivan","name":NAME[1],"alternateName":NAME[0],"url":BASE,"email":"mailto:"+MAIL,"jobTitle":s.t(ROLE),"worksFor":{"@type":"Organization","name":"Abto Software"},"alumniOf":{"@type":"CollegeOrUniversity","name":LP[1]},"knowsLanguage":["uk","en"],"knowsAbout":["C#",".NET","Angular","PostgreSQL","AWS","Terraform","Unity"],"sameAs":[GH,LI]}
def main(s,title,desc,body,ld=None,cls=''):
    t=s.t;ph=photo();cur=s.path
    li=lambda p,n:f'<li><a href="{s.u(p)}"{" aria-current=page" if p==cur else (" class=in" if p and cur.startswith(p+"/") else "")}>{t(n)}</a></li>'
    pic=f'<img class="photo" src="{s.a(ph)}" width="104" height="104" alt="{t(NAME)}">' if ph else f'<div class="photo ph" aria-hidden="true">{t("ІШ","IS")}</div>'
    side=f'''<header class="side"><a class="who" href="{s.u('')}">{pic}<span><strong>{t(NAME)}</strong><span class="q">{t(ROLE)}</span></span></a>
<nav aria-label="{t('Сторінки','Pages')}"><ul>{li('',('Про мене','About'))}{li('experience',('Досвід','Experience'))}{li('notes',('Нотатки','Notes'))}</ul><p class="lab">{t('Проєкти','Projects')}</p><ul>{li('crownweave',('CrownWeave','CrownWeave'))}{li('siteshade',('SiteShade','SiteShade'))}</ul></nav>{s.lang()}</header>'''
    emit(s,title,desc,'main',f'<div class="wrap">{side}<div class="col"><main id="main" class="{cls}">{body}</main>{s.foot()}</div></div>',ld)
def nlist(s,h):return '<ul class="notes">'+''.join(f'<li><a href="{s.u("notes/"+k)}"><{h}>{s.t(a)}</{h}><p>{s.t(b)}</p><time datetime="{d}">{date(s,d)}</time></a></li>' for k,d,a,b,_ in NOTES)+'</ul>'
M=(['','січня','лютого','березня','квітня','травня','червня','липня','серпня','вересня','жовтня','листопада','грудня'],['','January','February','March','April','May','June','July','August','September','October','November','December'])
def date(s,d):y,m,q=d.split('-');return f'{int(q)} {M[s.k][int(m)]} {y}'
SVG=re.search(r'<svg viewBox="0 0 1200 560">.*?</svg></svg>',open(H+'/scene.html',encoding='utf-8').read(),re.S)[0]
def scene(s,cls):
    g=SVG
    if s.l=='uk':g=g.replace('The quiet hour','Тиха година,').replace('before the harbour wakes','перш ніж прокинеться гавань')
    g=re.sub(r'(<text x="44" y="176" font-size=")52','\\g<1>50',g);g=re.sub(r'(<text x="44" y="236" font-size=")\d+','\\g<1>'+('34' if s.l=='uk' else '40'),g)
    return f'<div class="pg {cls}" aria-hidden="true">{g}</div>'
def home(l):
    s=P(l,'');t=s.t
    pile=''.join(f'<a class="zoom p{i}" href="{s.a("img/"+n+".webp")}" data-cap="{e(t(PIC[n][0]))}">{s.im(n+"-s",t(PIC[n][1]))}</a>' for i,n in enumerate(['hills','found','sunken','walls','coast','realm']))
    b=f'''<section class="intro"><h1>{t('Про мене','About me')}</h1>{''.join(f'<p>{t(x)}</p>' for x in BIO)}<dl class="now">{''.join(f'<div><dt>{t(a)}</dt><dd>{t(c)}</dd></div>' for a,c in NOW)}</dl></section>
<section class="work" aria-labelledby="w"><h2 id="w">{t('Проєкти','Projects')}</h2>
<article class="card rv"><div class="txt"><p class="q">{t('Гра, у розробці','Game, in development')}</p><h3>CrownWeave</h3><p>{t(CW)}</p>{s.btn('crownweave',t('Про гру','About the game'),'main')}</div><div class="pile">{pile}</div></article>
<article class="card rv"><div class="txt"><p class="q">{t('Розширення для Chrome','Chrome extension')}</p><h3>SiteShade</h3><p>{t(SS)}</p>{s.btn('siteshade',t('Про розширення','About the extension'),'main')}</div><div class="split">{scene(s,'lt')}{scene(s,'dk')}</div></article></section>
<section><h2>{t('Досвід','Experience')}</h2><dl class="hl rv">{''.join(f'<div><dt>{t(a)}</dt><dd>{t(c)}</dd></div>' for a,c in HL)}</dl>{s.btn('experience',t('Докладніше','More'))}</section>
<section><h2>{t('Нотатки','Notes')}</h2>{nlist(s,'h3')}</section>'''
    main(s,t('Іван Шелемба, full stack інженер','Ivan Shelemba, full stack engineer'),t(BIO[0]),b,{"@context":"https://schema.org","@graph":[PERSON(s),{"@type":"WebSite","url":BASE,"name":t(NAME),"inLanguage":s.l}]})
def experience(l):
    s=P(l,'experience');t=s.t
    b=f'''<h1>{t('Досвід','Experience')}</h1>
<section class="job"><div class="jh"><h2>Abto Software</h2><p class="q">Software Engineer, {t('з березня 2021','since March 2021')}</p></div>{''.join(f'<div class="grp rv"><h3>{t(a)}</h3><ul>'+''.join(f'<li>{t(x)}</li>' for x in c)+'</ul></div>' for a,c in EXP)}</section>
<section class="job"><div class="jh"><h2>{t('Ігри','Games')}</h2><p class="q">{t('Хобі, з 2026 року','Hobby, since 2026')}</p></div><div class="grp one"><p>{t(HOB)}</p>{s.btn('crownweave','CrownWeave')}</div></section>
<section><h2>{t('Технології','Technologies')}</h2><dl class="now wide">{''.join(f'<div><dt>{t(a)}</dt><dd>{t(c)}</dd></div>' for a,c in SK)}</dl></section>
<section><h2>{t('Освіта','Education')}</h2><dl class="now wide">{''.join(f'<div><dt>{y}</dt><dd>{t(a)}<br><span class="q">{t(c)}</span></dd></div>' for y,a,c in EDU)}</dl></section>'''
    main(s,t('Досвід, Іван Шелемба','Experience, Ivan Shelemba'),t('Досвід Івана Шелемби: .NET, Angular, PostgreSQL, AWS, Terraform, архітектура та інфраструктура вебплатформ.','Experience of Ivan Shelemba: .NET, Angular, PostgreSQL, AWS, Terraform, architecture and infrastructure of web platforms.'),b)
def notes(l):
    s=P(l,'notes');t=s.t
    main(s,t('Нотатки, Іван Шелемба','Notes, Ivan Shelemba'),t('Короткі технічні нотатки про архітектуру, бази даних та розробку гри.','Short technical notes on architecture, databases and game development.'),f"<h1>{t('Нотатки','Notes')}</h1>{nlist(s,'h2')}")
    for k,d,a,b,tx in NOTES:
        s=P(l,'notes/'+k);t=s.t
        body=''.join(f'<h2>{t(x)[1:]}</h2>' if x[0][0]=='#' else f'<p>{t(x)}</p>' for x in tx)
        main(s,f'{t(a)}, {t(NAME)}',t(b),f'<article class="note"><p class="q"><time datetime="{d}">{date(s,d)}</time></p><h1>{t(a)}</h1><p class="ldp">{t(b)}</p>{body}<p class="back"><a class="btn" href="{s.u("notes")}">{I["back"]}{t("Усі нотатки","All notes")}</a></p></article>',
          {"@context":"https://schema.org","@type":"BlogPosting","headline":t(a),"datePublished":d,"inLanguage":s.l,"author":{"@type":"Person","@id":BASE+"#ivan","name":t(NAME),"url":BASE}})
def bar(s,name):return f'<header class="bar"><a class="home" href="{s.u("")}">{I["back"]}{s.t(NAME)}</a><span class="nm" aria-hidden="true">{name}</span>{s.lang()}</header>'
LG=lambda n:[(n+'/privacy',('Політика конфіденційності','Privacy policy')),(n+'/terms',('Умови користування','Terms of use'))]
def game(l):
    s=P(l,'crownweave');t=s.t;C=civ.UK if l=='uk' else civ.EN
    keys='persia egypt maya phoenicia rome qin scythia athens maurya sumer'.split()
    land=['hills','shore','coast','fog','sunken']
    b=bar(s,'CrownWeave')+f'''<main id="main">
<section class="hero">{s.im('hero','',False)}<div class="ht"><h1>CrownWeave</h1><p>{t('Стратегія про давній світ, у якому сусіди пам’ятають кожну зраду.','A strategy set in the ancient world, where neighbours remember every betrayal.')}</p></div></section>
<dl class="facts"><div><dt>{t('Жанр','Genre')}</dt><dd>{t('Покрокова стратегія','Turn-based strategy')}</dd></div><div><dt>{t('Платформи','Platforms')}</dt><dd>Windows, Android</dd></div><div><dt>{t('Режими','Modes')}</dt><dd>{t('Наодинці або з друзями','Alone or with friends')}</dd></div><div><dt>{t('Рушій','Engine')}</dt><dd>Unity, C#</dd></div><div><dt>{t('Стан','Status')}</dt><dd>{t('У розробці','In development')}</dd></div></dl>
<section class="sec rv"><div class="say"><h2>{t('Щоразу новий світ','A new world every time')}</h2><p>{t('Гори, ріки, архіпелаги й крига складаються заново для кожної партії. Незвідані землі закриває туман, а погода й час доби змінюють вигляд карти.','Mountains, rivers, archipelagos and ice are laid out anew for every game. Unknown land is covered by fog, and weather and time of day change how the map looks.')}</p></div>
<div class="lands" data-tabs><div class="stage">{''.join(f'<figure data-i="{i}"{" class=on" if i==0 else " aria-hidden=true"}>{s.im(n,t(PIC[n][1]))}</figure>' for i,n in enumerate(land))}</div><div class="tabs" role="group" aria-label="{t('Місцевості','Landscapes')}">{''.join(f'<button type="button" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}">{t(PIC[n][0])}</button>' for i,n in enumerate(land))}</div></div></section>
<section class="sec rv"><div class="say"><h2>{t('Міста ростуть просто на карті','Cities grow right on the map')}</h2><p>{t('Під час заснування місто отримує своє призначення: ремісниче, мистецьке, військове, наукове чи торгове. Далі воно розростається районами, і багато залежить від того, що стоїть поруч.','When you found a city, you choose its purpose: crafts, arts, military, science or trade. Then it grows by districts, and much depends on what stands next to what.')}</p></div>
<div class="shots c">{s.fig('found','w')}{s.fig('wall','m')}<div class="pan">{s.fig('city')}{s.fig('build')}</div></div></section>
<section class="lead rv" aria-labelledby="rl"><div class="say"><h2 id="rl">{t('Десять правителів','Ten rulers')}</h2><p>{t('У кожного своя сила, на яку можна спертися, і слабкість, про яку варто пам’ятати.','Each has a strength to build on and a weakness to watch.')}</p></div>
<div class="car" role="group" aria-roledescription="{t('карусель','carousel')}" aria-label="{t('Правителі','Rulers')}"><div class="rs">{''.join(f"""<article data-r="{k}" {'class=on' if i==0 else 'inert'}><div class="rv-pic"><img src="{s.a('rulers/'+k+'.webp')}" width="1280" height="720" alt="{e(C[k][1])}" loading="lazy" decoding="async"><video muted playsinline loop preload="none" data-src="{s.a('rulers/'+k+'.mp4')}" aria-hidden="true"></video></div><div class="rt"><p class="q">{C[k][0]}</p><h3>{C[k][1]}</h3><p class="ti">{C[k][2]}</p><p>{C[k][3]}</p><dl><div><dt>{C[k][4]}</dt><dd>{C[k][5]}</dd></div><div><dt>{t('Слабкість','Weakness')}</dt><dd>{C[k][6]}</dd></div></dl></div></article>""" for i,k in enumerate(keys))}</div>
<div class="ctl"><button class="rnd prev" type="button" aria-label="{t('Попередній правитель','Previous ruler')}">{I['back']}</button><div class="faces">{''.join(f'<button type="button" data-r="{k}" aria-pressed="{"true" if i==0 else "false"}" aria-label="{e(C[k][1])}, {e(C[k][0])}"><img src="{s.a("rulers/"+k+"-face.webp")}" width="96" height="96" alt="" loading="lazy"></button>' for i,k in enumerate(keys))}</div><button class="rnd next" type="button" aria-label="{t('Наступний правитель','Next ruler')}">{I['arr']}</button><button class="rnd mot" type="button" aria-pressed="false" aria-label="{t('Зупинити рух','Pause motion')}">{I['pause']}</button></div></div></section>
<section class="sec side rv"><div class="say"><h2>{t('Слово має вагу','A word has weight')}</h2><p>{t('З сусідами можна торгувати, укладати відкриті й таємні угоди, позичати золото та засилати шпигунів. Довіру легко втратити й довго повертати.','You can trade with neighbours, make open and secret deals, lend gold and send spies. Trust is easy to lose and slow to win back.')}</p></div>{s.fig('cyrus')}</section>
<section class="sec rv"><div class="say"><h2>{t('Мури, армії та облоги','Walls, armies and sieges')}</h2><p>{t('Мури зводять по краях своїх земель і вночі освітлюють смолоскипами. Загони об’єднуються в армії, а для чужих стін є катапульти й бомбарди.','Walls are raised along the edges of your land and lit with torches at night. Units join into armies, and there are catapults and bombards for the walls of others.')}</p></div>
<div class="shots a">{s.fig('walls','w')}{s.fig('siege','m')}<div class="pan">{s.fig('army')}{s.fig('builder')}</div></div></section>
<section class="win rv"><div class="say"><h2>{t('Чотири шляхи до перемоги','Four ways to win')}</h2></div><div class="wg"><img src="{s.a('img/crown.webp')}" width="{size('crown.webp')[0]}" height="{size('crown.webp')[1]}" alt="{t('Плетена корона із золота та самоцвітів','A woven crown of gold and gems')}" loading="lazy"><dl>{''.join(f'<div><dt>{t(a)}</dt><dd>{t(c)}</dd></div>' for a,c in WIN)}</dl></div></section>
<section class="sec rv"><div class="say"><h2>{t('Знання завжди поруч','Knowledge at hand')}</h2><p>{t('Дерево технологій веде від рибальства до великих кораблів і пороху. Енциклопедія пояснює правила просто під час гри.','The technology tree leads from fishing to great ships and gunpowder. The encyclopedia explains the rules while you play.')}</p></div><div class="two">{s.fig('tech')}{s.fig('wiki')}</div></section>
<section class="made rv"><h2>{t('Як це зроблено','How it is made')}</h2><p>{t('Правила гри лежать в окремій бібліотеці .NET і не залежать від Unity. Правителі та юніти зібрані в Blender скриптами на Python.','The rules live in a separate .NET library and do not depend on Unity. Rulers and units are built in Blender with Python scripts.')}</p><p class="ln"><a class="btn" href="{s.u('notes/deterministic-rules')}">{t(NOTES[2][2])}{I['arr']}</a><a class="btn" href="{s.u('notes/rival-turns')}">{t(NOTES[1][2])}{I['arr']}</a></p></section>
</main>'''+s.foot('g',LG('crownweave'))
    emit(s,t('CrownWeave, покрокова стратегія','CrownWeave, a turn-based strategy game'),t(CW),'game',b,{"@context":"https://schema.org","@type":"VideoGame","name":"CrownWeave","url":BASE+('uk/' if l=='uk' else '')+'crownweave/',"image":BASE+"assets/share/crownweave-"+l+".jpg","description":t(CW),"genre":"Turn-based strategy","gamePlatform":["Windows","Android"],"playMode":["SinglePlayer","MultiPlayer"],"author":PERSON(s)},'crownweave')
def shade(l):
    s=P(l,'siteshade');t=s.t
    pals=[('original',('Оригінал','Original')),('warm',('Тепла','Warm')),('graphite',('Графіт','Graphite')),('oled',('OLED','OLED'))]
    rng=[('depth',('Глибина фону','Background depth'),45),('softness',('М’якість контрасту','Contrast softness'),35),('warmth',('Теплота','Warmth'),0)]
    b=bar(s,'SiteShade')+f'''<main id="main"><section class="top"><div><h1>SiteShade</h1><p class="ldp">{t(SS)}</p></div><dl class="facts"><div><dt>{t('Браузер','Browser')}</dt><dd>Chrome 140+</dd></div><div><dt>{t('Версія','Version')}</dt><dd>1.0.0</dd></div><div><dt>{t('Меню','Menu')}</dt><dd>{t('12 мов','12 languages')}</dd></div></dl></section>
<section class="demo" aria-labelledby="dm"><div class="win1"><div class="chrome" aria-hidden="true"><i></i><i></i><i></i></div>{scene(s,'live')}</div>
<form class="ctrl"><h2 id="dm">{t('Спробуйте на прикладі','Try it on an example')}</h2><p class="q">{t('Кольори тла, тексту й кнопки рахує той самий код, що працює в розширенні.','Background, text and button colours are computed by the same code that runs in the extension.')}</p>
<fieldset><legend>{t('Палітра','Palette')}</legend><div class="pals">{''.join(f'<label><input type="radio" name="palette" value="{k}"{" checked" if k=="graphite" else ""}><span>{t(n)}</span></label>' for k,n in pals)}</div></fieldset>
{''.join(f'<div class="sl"><label for="{k}">{t(n)}</label><output for="{k}">{v}%</output><input type="range" id="{k}" name="{k}" min="0" max="100" value="{v}"></div>' for k,n,v in rng)}</form></section>
<section class="feat"><h2>{t('Як воно поводиться','How it behaves')}</h2><dl>{''.join(f'<div><dt>{t(a)}</dt><dd>{t(c)}</dd></div>' for a,c in SF)}</dl></section>
<section class="pics"><figure><a class="zoom" href="{s.a(f'img/shade-{l}-2.webp')}">{s.im('',t('Меню SiteShade з палітрами й повзунками','SiteShade menu with palettes and sliders'),f=f'shade-{l}-2.webp')}</a><figcaption>{t('Меню розширення','Extension menu')}</figcaption></figure><figure><a class="zoom" href="{s.a(f'img/shade-{l}-4.webp')}">{s.im('',t('Сторінка з графіками у світлому й темному вигляді','A page with charts, light and dark'),f=f'shade-{l}-4.webp')}</a><figcaption>{t('Сторінка з графіками','A page with charts')}</figcaption></figure></section>
<section class="priv"><h2>{t('Приватність','Privacy')}</h2><p>{t('Немає облікового запису, реклами чи аналітики. Налаштування лишаються у вашому браузері, розробник не отримує жодних даних.','No account, ads or analytics. Your settings stay in your browser, and the developer receives no data.')}</p>{s.btn('siteshade/privacy',t('Політика конфіденційності','Privacy policy'))}</section></main>'''+s.foot('g',LG('siteshade'))
    emit(s,t('SiteShade, темна тема для сайтів','SiteShade, a dark theme for websites'),t(SS),'shade',b,{"@context":"https://schema.org","@type":"SoftwareApplication","name":"SiteShade","url":BASE+('uk/' if l=='uk' else '')+'siteshade/',"image":BASE+"assets/share/siteshade-"+l+".jpg","applicationCategory":"BrowserApplication","operatingSystem":"Chrome 140+","softwareVersion":"1.0.0","author":PERSON(s)},'siteshade','shade')
def md(x):
    o=[];ul=False
    def inl(q):
        q=e(q).replace('&#x27;','’');q=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',q);q=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',q);return re.sub(r'`([^`]+)`',r'<code>\1</code>',q)
    for p in x.strip().split('\n'):
        if ul and not p.startswith('- '):o.append('</ul>');ul=False
        if p.startswith('## '):o.append(f'<h2>{inl(p[3:])}</h2>')
        elif p.startswith('# '):o.append(f'<h1>{inl(p[2:])}</h1>')
        elif p.startswith('- '):
            if not ul:o.append('<ul>');ul=True
            o.append(f'<li>{inl(p[2:])}</li>')
        elif p.strip():o.append(f'<p>{inl(p)}</p>')
    if ul:o.append('</ul>')
    return ''.join(o)
DOC=[('crownweave/privacy','crownweave-privacy'),('crownweave/terms','crownweave-terms'),('siteshade/privacy','siteshade-privacy'),('siteshade/terms','siteshade-terms'),('legal/website','site-privacy')]
def legal(l):
    names={}
    for p,f in DOC:
        s=P(l,p);x=open(f'{H}/{f}.{l}.md',encoding='utf-8').read();n=x.split('\n')[0][2:];names[p]=n
        first=re.sub(r'[*`\[\]]','',[q for q in x.split('\n')[3:] if q.strip() and not q.startswith(('Діє','Діють','Effective'))][0])
        main(s,n,first[:155],f'<article class="note doc">{md(x)}<p class="back"><a class="btn" href="{s.u("legal")}">{I["back"]}{s.t("Усі документи","All documents")}</a></p></article>')
    s=P(l,'legal');t=s.t;row=lambda ps:'<ul class="docs">'+''.join(f'<li><a href="{s.u(p)}">{names[p]}</a></li>' for p in ps)+'</ul>'
    main(s,t('Юридичні документи, Іван Шелемба','Legal, Ivan Shelemba'),t('Політики конфіденційності та умови користування CrownWeave і SiteShade.','Privacy policies and terms of use for CrownWeave and SiteShade.'),f'''<h1>{t('Юридичні документи','Legal')}</h1><section class="lg"><h2>CrownWeave</h2>{row(['crownweave/privacy','crownweave/terms'])}</section><section class="lg"><h2>SiteShade</h2>{row(['siteshade/privacy','siteshade/terms'])}</section><section class="lg"><h2>{t('Цей сайт','This website')}</h2>{row(['legal/website'])}</section><section class="lg"><h2>{t('Підтримка','Support')}</h2><p>{t('Питання про гру, розширення чи ваші дані можна надіслати на','Questions about the game, the extension or your data can be sent to')} <a href="mailto:{MAIL}">{MAIL}</a>.</p></section>''')
if __name__=='__main__':
    for l in('en','uk'):home(l);experience(l);notes(l);game(l);shade(l);legal(l)
    A=O+'/assets';os.makedirs(A+'/img',exist_ok=True)
    if SRC.startswith(H):
     for f in os.listdir(SRC):shutil.copy(f'{SRC}/{f}',A+'/img/'+f)
    for d in('rulers','fonts','share'):
        if os.path.isdir(f'{H}/{d}'):shutil.copytree(f'{H}/{d}',f'{A}/{d}',dirs_exist_ok=True)
    if photo():shutil.copy(f'{H}/{photo()}',A)
    base=open(H+'/base.css',encoding='utf-8').read()
    for c in('main','game','shade'):
        x=base+open(f'{H}/{c}.css',encoding='utf-8').read();x=re.sub(r'/\*.*?\*/','',x,flags=re.S);x=re.sub(r'\n\s*','\n',x)
        open(f'{A}/{c}.css','w',encoding='utf-8',newline='\n').write(x)
    shutil.copy(H+'/site.js',A);shutil.copy(H+'/icon.svg',A);shutil.copy(H+'/shade.bundle.js',A+'/shade.js')
    urls=''.join('<url><loc>%s</loc>%s</url>\n'%(BASE+('uk/' if l=='uk' else '')+(p+'/' if p else ''),''.join(f'<xhtml:link rel="alternate" hreflang="{q}" href="{BASE}{"uk/" if q=="uk" else ""}{p+"/" if p else ""}"/>' for q in('en','uk'))) for p in ALL for l in('en','uk'))
    open(O+'/sitemap.xml','w',newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+urls+'</urlset>\n')
    open(O+'/robots.txt','w',newline='\n').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n');open(O+'/.nojekyll','w').close()
    open(O+'/404.html','w',encoding='utf-8',newline='\n').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title><meta name="robots" content="noindex"><style>body{margin:0;min-height:100vh;display:grid;place-content:center;background:#15181c;color:#d5dade;font:18px/1.6 system-ui,sans-serif;padding:2rem}a{color:#9cc3b5}</style></head><body><main><h1>Page not found</h1><p><a href="/">Home</a> · <a href="/uk/" lang="uk">На головну</a></p></main></body></html>')
    print(len(ALL)*2,'pages')
