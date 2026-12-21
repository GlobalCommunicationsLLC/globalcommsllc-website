import json, os, re, html, shutil, urllib.parse
from data import STORES, SERVICES, VALUES, REVIEWS, DROP_POSTS

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(SRC), "public")
E = html.escape
HOURS = "Mon–Sat 10am–8pm · Sun hours vary by store"
EMAIL = "info@globalcommsllc.com"
FB = "https://www.facebook.com/61555144528705"
LI = "https://www.linkedin.com/company/global-communications-texas"
JOB = "https://jobs.gusto.com/postings/global-communications-llc-retail-sales-consultant-2200543f-e471-4b0a-8c35-c92660a2bf27"

NAV = [("index.html", "Home"), ("apply-now.html", "Careers"), ("about-us.html", "About"),
       ("events.html", "News & recognition"), ("locations.html", "Stores"), ("contact-us.html", "Contact")]


NAME = "Global Communications"
TAG = "AT&amp;T Authorized Retailer"
def _brand_text(t):
    out=[];i=0
    while True:
        j=t.find(NAME,i)
        if j<0: out.append(t[i:]); break
        k=j+len(NAME); out.append(t[i:k]); rest=t[k:]
        if re.match(r"\s*(LLC|,? an? AT&amp;T Authorized|,? AT&amp;T Authorized|\(AT&amp;T Authorized|· AT&amp;T)", rest) or re.match(r"\s*$", rest) and not t.strip()!=NAME:
            i=k; continue
        before=t[max(0,j-6):j].lower()
        if rest.startswith(" ,"):
            rest=rest[1:]; t=t[:k]+rest
        if re.search(r"\b(the|our|a|any|every)\s$", before) or re.match(r"\s+(team|family|families|locations?|stores?|experience|way|culture|employees?)\b", rest):
            out.append(f" ({TAG})")
        elif rest[:1] in (",",".",";",":","!","?",")","") or rest.startswith("—") or rest.startswith(" —"):
            out.append(f", an {TAG}")
        else:
            out.append(f", an {TAG},")
        i=k
    return "".join(out)

def brand(html_doc):
    head_end=html_doc.find("<body>")
    head,body=html_doc[:head_end],html_doc[head_end:]
    parts=re.split(r"(<script.*?</script>|<style.*?</style>|<[^>]+>)", body, flags=re.S)
    for n,p in enumerate(parts):
        if p and not p.startswith("<"):
            parts[n]=_brand_text(p)
    return head+"".join(parts)

def maps(addr):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(addr)

def page(path, title, desc, body, active=None):
    depth = path.count("/")
    r = "../" * depth
    nav = "".join(f'<a href="{r}{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    stores_f = "".join(f'<li><a href="{r}locations.html#{s[0].lower().replace(" ", "-")}">{s[0]}</a></li>' for s in STORES)
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Website for Global Communications, an AT&amp;T Authorized Retailer with nine stores around Houston. Visitors browse fiber, wireless and small business services, find store addresses and hours, meet the team, read community event news, apply for jobs and send a message. Clean white and AT&amp;T-blue business site with store photos.">
<meta name="description" content="{E(desc)}">
<link rel="icon" href="{r}img/logo_png.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}styles.css">
</head><body>
<div class="top">Now hiring bilingual sales consultants and store leaders.<a href="{r}apply-now.html#openings">See open roles</a></div>
<header class="site"><div class="wrap">
<a class="logo" href="{r}index.html" aria-label="Global Communications home"><img src="{r}img/logo.webp" alt="Global Communications" width="150" height="52"></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false" id="mb">☰</button>
<nav class="main" id="nav">{nav}</nav>
<a class="btn" href="{r}apply-now.html#openings">Apply now</a>
</div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap">
<div class="cols">
<div><a class="flogo" href="{r}index.html"><img src="{r}img/logo.webp" alt="Global Communications"></a>
<p>Houston's AT&amp;T Authorized Retailer for fiber, wireless and small business service. Hablamos español.</p></div>
<div><h4>Our stores</h4><ul>{stores_f}</ul></div>
<div><h4>Visit</h4><ul><li>Mon–Sat 10am–8pm</li><li>Sunday hours vary by store, <a href="{r}locations.html">see each store</a></li>
<li style="margin-top:10px"><strong style="color:#fff">Corporate office</strong></li><li>800 Wilcrest Dr, Suite 206<br>Houston, TX 77042</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="{r}about-us.html">About us</a></li><li><a href="{r}apply-now.html">Careers</a></li><li><a href="{r}events.html">News &amp; recognition</a></li><li><a href="{r}services.html">Our services</a></li><li><a href="{FB}">Facebook</a></li><li><a href="{LI}">LinkedIn</a></li></ul></div>
</div>
<div class="legal"><span>© 2026 Global Communications LLC. AT&amp;T Authorized Retailer. AT&amp;T and FirstNet are trademarks of AT&amp;T Intellectual Property.</span><a href="{r}legal-notice.html">Legal notice &amp; privacy</a></div>
</div></footer>
<script>{{
const b=document.getElementById('mb'),n=document.getElementById('nav');
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});
for(const f of document.querySelectorAll('form.f')){{f.addEventListener('submit',e=>{{e.preventDefault();const d=new FormData(f);
const subj='Website message: '+(d.get('topic')||'General')+' ('+d.get('first')+' '+d.get('last')+')';
const body='Name: '+d.get('first')+' '+d.get('last')+'\\nEmail: '+d.get('email')+'\\nPhone: '+(d.get('phone')||'')+'\\nTopic: '+(d.get('topic')||'')+'\\n\\n'+(d.get('message')||'');
location.href='mailto:{EMAIL}?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(body);
f.querySelector('.result').innerHTML='<div class="ok">Your email app should open with your message ready to send. If it doesn\\'t, email us at {EMAIL}.</div>';}})}}
const pk=document.querySelectorAll('.pick'),pd=document.getElementById('picked');
for(const p of pk){{p.addEventListener('click',()=>{{for(const q of pk)q.setAttribute('aria-pressed',q===p);const n=p.dataset.store;
pd.innerHTML='<b></b> · <span></span><br>Great choice. When the application asks for your preferred location, choose <b></b>.';const bs=pd.querySelectorAll('b');bs[0].textContent=n;bs[1].textContent=n;pd.querySelector('span').textContent=p.dataset.addr;
for(const a of document.querySelectorAll('.apply'))a.textContent='Apply at '+n;}})}}
for(const s of document.querySelectorAll('.slider')){{const t=s.querySelector('.track');
s.querySelector('.prev').addEventListener('click',()=>t.scrollBy({{left:-t.clientWidth*.9,behavior:'smooth'}}));
s.querySelector('.next').addEventListener('click',()=>t.scrollBy({{left:t.clientWidth*.9,behavior:'smooth'}}));}}
}}</script>
</body></html>'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)

def phero(h, lead):
    return f'<section class="phero"><div class="wrap"><h1>{h}</h1><p class="lead">{lead}</p></div></section>'

# ---------- posts ----------
posts = [p for p in json.load(open(os.path.join(SRC, "posts.json")))
         if not re.fullmatch(r"[a-z]+-[a-z]", p["slug"]) and p["slug"] not in DROP_POSTS]
posts.sort(key=lambda p: p["date"], reverse=True)

def clean(h):
    h = re.sub(r"<(/?)(\w+)[^>]*?(href=\"[^\"]*\")?[^>]*>", lambda m: f"<{m.group(1)}{m.group(2)}{(' ' + m.group(3)) if m.group(3) and m.group(2)=='a' else ''}>", h)
    h = re.sub(r"<(/?)h5>", r"<\1h3>", h)
    h = re.sub(r"<p>\s*(👉\s*)?(www\.)?globalcommsllc\.com\s*</p>", "", h)
    return h

def excerpt(h, n=150):
    t = re.sub(r"<[^>]+>", " ", h); t = html.unescape(re.sub(r"\s+", " ", t)).strip()
    return t[:n].rsplit(" ", 1)[0] + "…"

def fdate(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def post_card(p, r=""):
    return f'''<article class="card"><img src="{r}img/events/{p["slug"]}.webp" alt="" loading="lazy" width="560" height="420">
<div class="body"><span class="meta">{fdate(p["date"])}</span><h3>{E(p["title"])}</h3><p>{E(excerpt(p["html"]))}</p>
<a class="more" href="{r}events/{p["slug"]}.html">Read more →</a></div></article>'''

# ---------- shared blocks ----------
def contact_form(heading="Get in touch", lead="Questions about working with us, one of our stores, or anything else? Send us a note and our team will get back to you."):
    return f'''<section class="band cream" id="contact"><div class="wrap" style="display:grid;gap:40px;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));align-items:start">
<div><h2>{heading}</h2><p class="lead">{lead}</p><p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br><strong>Store hours:</strong> {HOURS}</p><p class="meta">Se habla español.</p></div>
<form class="f" data-kind="contact"><label>First name<input name="first" autocomplete="given-name" required></label><label>Last name<input name="last" autocomplete="family-name" required></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label><label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
<label class="full">I'm reaching out about<select name="topic"><option>Careers and job openings</option><option>One of our stores</option><option>Something else</option></select></label>
<label class="full">Message<textarea name="message"></textarea></label>
<div class="full"><button class="btn" type="submit">Send</button></div><div class="full result" aria-live="polite"></div></form>
</div></section>'''

def stars(v):
    full=int(v); half=1 if v-full>=0.5 else 0
    return "★"*full+("½" if half else "")

def gbadge(s):
    return f'''<a class="gbadge" href="https://www.google.com/maps/place/?q=place_id:{s[7]}" aria-label="{s[5]} out of 5 stars from {s[6]} Google reviews">
<span class="gstars" aria-hidden="true">★★★★★<span style="width:{s[5]/5*100:.0f}%">★★★★★</span></span><b>{s[5]:.1f}</b><span>{s[6]} Google reviews</span></a>'''

def stores_list(r=""):
    return "".join(f'''<article class="card" id="{s[0].lower().replace(' ', '-')}"><div class="body"><h3>{s[0]}</h3>{gbadge(s)}
<p>{s[1]}<br>{s[2]}</p><p><a href="tel:+1{s[3].replace('-', '')}">{s[3]}</a></p><p class="meta">Mon–Sat 10am–8pm · Sun {s[4]}</p>
<a class="more" href="{maps(s[1] + ', ' + s[2])}">Get directions →</a></div></article>''' for s in STORES)

TOTAL_REVIEWS = sum(s[6] for s in STORES)
AVG = sum(s[5]*s[6] for s in STORES) / TOTAL_REVIEWS

# ---------- home ----------
from careers import JOBS, LADDER, STEPS, FAQ, PERKS
reviews = "".join(f'<figure class="rev"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{E(q)}”</blockquote><figcaption>{E(n)}</figcaption></figure>' for n, q in REVIEWS)
home_ladder = "".join(f'<li><i>{ab}</i><b>{t}</b><span>{d}</span></li>' for ab, t, d in LADDER)
home = f'''
<style>
.hero{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);background:var(--deep);color:#fff;min-height:min(74vh,600px)}}
.hero .txt{{padding:56px 40px 56px max(20px,calc((100vw - 1240px)/2 + 20px));display:flex;flex-direction:column;justify-content:center;align-items:flex-start}}
.hero h1{{max-width:13ch}}.hero p{{font-size:19px;max-width:44ch;color:#dbe7ed}}.hero .acts{{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}}
.hero img{{width:100%;height:100%;object-fit:cover;object-position:35% 45%}}
@media(max-width:860px){{.hero{{grid-template-columns:1fr}}.hero img{{order:-1;aspect-ratio:4/3;height:auto}}.hero .txt{{padding:36px 20px 44px}}}}
.award{{background:var(--blue);color:#fff;padding:34px 0}}.award .wrap{{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));align-items:center}}
.award .big{{font-family:"Playfair Display",serif;font-size:26px;line-height:1.15}}.award b{{display:block;font-size:34px;font-family:"Playfair Display",serif}}.award span{{font-size:15px;opacity:.92}}
.why{{display:grid;gap:28px 40px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}}.why h3{{font-family:"Open Sans",sans-serif;font-size:18px;color:var(--blue-d);margin-bottom:6px}}.why p{{color:var(--mut);margin:0}}
.slider{{position:relative}}.track{{display:flex;gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px;scrollbar-width:thin}}
.rev{{flex:0 0 min(86%,360px);scroll-snap-align:start;margin:0;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:var(--r);padding:24px}}
.rev blockquote{{margin:10px 0 14px;font-size:16px}}.rev figcaption{{font-weight:700}}.stars{{color:#ffc642;letter-spacing:2px}}
.sl-btns{{display:flex;gap:10px;margin-top:18px}}.sl-btns button{{width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.4);background:none;color:#fff;font-size:20px;cursor:pointer}}
.head-row{{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:end;margin-bottom:28px}}.head-row h2{{margin:0}}
.vid{{position:relative;aspect-ratio:16/9;border-radius:var(--r);overflow:hidden;background:#000;box-shadow:0 18px 40px rgba(6,39,58,.18)}}.vid iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
.storechips{{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 28px}}.storechips a{{padding:10px 16px;border-radius:999px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);font-weight:600}}.storechips a:hover{{border-color:var(--blue);color:var(--blue-d)}}
</style>
<section class="hero"><div class="txt">
<span class="chip">Now hiring · Se habla español</span>
<h1 style="margin-top:16px">Grow your career with Houston's Premier AT&amp;T Authorized Retailer</h1>
<p class="award-line"><b>Named AT&amp;T's 2026 Authorized Retailer of the Year in the Houston market.</b></p>
<p>Nine AT&amp;T stores, a team that treats you like family, and a clear path from your first sale to running a store.</p>
<div class="acts"><a class="btn" href="apply-now.html#openings">See open roles</a><a class="btn ghost" href="#video">Watch the 60-second video</a></div>
</div><img src="img/hero.webp" alt="Global Communications AT&amp;T store on N Shepherd Dr in the Heights" width="1600" height="1200"></section>
<section class="award"><div class="wrap">
<div class="big">Houston's Premier AT&amp;T Authorized Retailer<span style="display:block;font-size:.6em;font-weight:600;margin-top:6px">2026 Authorized Retailer of the Year, Houston market</span></div>
<div><b>9</b><span>stores across greater Houston</span></div>
<div><b>50+</b><span>years of combined AT&amp;T leadership experience</span></div>
<div><b>{AVG:.1f}★</b><span>average Google rating from {TOTAL_REVIEWS:,} reviews</span></div>
</div></section>
<section class="band" id="video"><div class="wrap" style="max-width:980px">
<div class="head-row"><div><h2>Work here in 60 seconds</h2><p class="lead" style="margin:0">A quick look at our stores, what you can earn, our benefits and how you move up.</p></div><a class="btn ghost" style="color:var(--blue-d)" href="apply-now.html#video">Watch the full video</a></div>
<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/CSL4S4UaN4g?rel=0" title="Work at Global Communications, AT&amp;T Authorized Retailer, in 60 seconds" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<p class="meta" style="margin-top:12px">Pay figures in the video are estimates from our 2027 pay plans and are not a guarantee of pay.</p>
</div></section>
<section class="band cream"><div class="wrap">
<div class="head-row"><div><h2>Your path to the top</h2><p class="lead" style="margin:0">Start on the sales floor and move up into leadership as we open new stores.</p></div><a class="btn ghost" style="color:var(--blue-d)" href="apply-now.html#path">Learn more</a></div>
<ol class="ladder">{home_ladder}</ol>
</div></section>
<section class="band"><div class="wrap">
<div class="head-row"><div><h2>Recognition</h2><p class="lead" style="margin:0">Top stores, community events and the people who make them happen.</p></div><a class="btn ghost" style="color:var(--blue-d)" href="events.html">All news &amp; recognition</a></div>
<div class="grid">{"".join(post_card(p) for p in [p for p in posts if not any(w in p["slug"] for w in ("iphone","valentines","savings","giveaway"))][:3])}</div></div></section>
<section class="band dark"><div class="wrap">
<h2>What you get</h2><p class="lead">Pay that rewards effort, benefits that matter, and a team that has your back.</p>
<div class="perks">{"".join(f"<div><h3>{t}</h3><p>{d}</p></div>" for t, d in PERKS)}</div>
<p style="margin-top:34px"><a class="btn white" href="apply-now.html#openings">See open roles</a></p></div></section>
<section class="band"><div class="wrap slider rv">
<h2>Our teams make the difference</h2><p class="lead">What customers say about the people in our stores.</p>
<div class="track" style="margin-top:28px">{reviews}</div>
<div class="sl-btns"><button class="prev" aria-label="Previous reviews">←</button><button class="next" aria-label="Next reviews">→</button></div>
</div></section>
<section class="band cream" style="padding-bottom:56px"><div class="wrap">
<h2>Nine stores, one near you</h2><p class="lead">Work close to home at any of our stores across Houston, Katy, Bellaire and Pasadena.</p>
<div class="storechips">{"".join(f'<a href="locations.html#{s[0].lower().replace(" ", "-")}">{s[0]}</a>' for s in STORES)}</div>
<p class="meta">Shopping for AT&amp;T service? Visit any of our stores, open Mon–Sat 10am–8pm. <a href="services.html">See what we offer</a>.</p>
</div></section>
{contact_form()}'''
page("index.html", "Global Communications | Careers at Houston's Premier AT&T Authorized Retailer",
     "Global Communications, AT&T's 2026 Authorized Retailer of the Year in the Houston market, is hiring bilingual sales consultants and store leaders across 9 Houston-area stores.", home, "index.html")

# ---------- about ----------
about = phero("Our story", "Building a strong AT&amp;T partnership in South Texas.") + f'''
<section class="band"><div class="wrap" style="display:grid;gap:44px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));align-items:center">
<div class="prose"><p>Global Communications was founded on January 1, 2024, with the acquisition of three locations from another Authorized Retailer. From day one, our senior leadership team has brought more than 50 years of combined experience managing and running AT&amp;T businesses, setting a strong foundation for sustainable growth.</p>
<p>Through our commitment to living our mission and upholding our core values every day, we quickly became one of AT&amp;T's top-performing partners in the South Texas (STX) market. In 2025 we expanded our footprint with two more locations, and in 2026 we opened in the Heights and acquired three more stores. Today we serve customers from nine locations across greater Houston, and in 2026 we were named AT&amp;T's Authorized Retailer of the Year in the Houston market.</p>
<p>We remain focused on growing responsibly while putting our people, our customers and our values at the center of everything we do.</p></div>
<img src="img/hero.webp" alt="Global Communications AT&amp;T store on N Shepherd Dr in the Heights" style="border-radius:var(--r);aspect-ratio:4/3;object-fit:cover;width:100%">
</div></section>
<section class="band dark"><div class="wrap"><h2>Our mission</h2><p style="font-size:clamp(19px,2.2vw,24px);max-width:60ch;line-height:1.5">Our mission is to be AT&amp;T's BEST partner by putting people at the heart of everything we do. We treat our employees and customers like family, supporting, empowering and celebrating them, so that together we can deliver extraordinary sales results. Every interaction is guided by integrity, accountability and a strong values-driven culture, ensuring our success is always built on doing what's right for our people, our partners and the communities we serve.</p></div></section>
<section class="band cream"><div class="wrap"><h2>Our core values</h2>
<div class="grid" style="margin-top:28px">{"".join(f'<article class="card"><div class="body"><h3 style="color:var(--blue-d)">{a}</h3><p>{b}</p></div></article>' for a, b in VALUES)}</div></div></section>
{contact_form()}'''
page("about-us.html", "About us | Global Communications", "Founded in 2024, Global Communications is one of AT&T's top-performing Authorized Retailers in South Texas.", about, "about-us.html")

# ---------- services ----------
svc = phero("Our services", "Innovation, reliability and premier customer service. From AT&amp;T Wireless to super fast fiber, your journey to seamless connectivity starts here.") + "".join(f'''
<section class="band{' cream' if i % 2 else ''}" id="{k}"><div class="wrap" style="display:grid;gap:44px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));align-items:center">
<img src="img/svc_{k}.webp" alt="" style="border-radius:var(--r);width:100%;aspect-ratio:4/3;object-fit:cover;{'order:2' if i % 2 else ''}" loading="lazy">
<div class="prose"><h2>{t}</h2>{"".join(f"<p>{x}</p>" for x in paras)}<p><a class="btn" href="locations.html">Visit a store</a></p></div></div></section>''' for i, (k, t, cta, short, paras) in enumerate(SERVICES)) + contact_form()
page("services.html", "Services | Global Communications", "AT&T Fiber, AT&T Wireless, Small Business plans and FirstNet from Global Communications in Houston.", svc, "services.html")

# ---------- events ----------
ev = phero("News &amp; recognition", "Awards, top performers, community events and the latest from our stores.") + f'''
<section class="band"><div class="wrap"><div class="grid">{"".join(post_card(p) for p in posts)}</div></div></section>'''
page("events.html", "News & recognition | Global Communications", "Awards, recognition and community events from Global Communications stores in Houston.", ev, "events.html")
for p in posts:
    body = f'''<article class="band"><div class="wrap" style="max-width:860px">
<p class="meta"><a href="../events.html">← All news &amp; recognition</a> · {fdate(p["date"])}</p><h1 style="font-size:clamp(30px,4.4vw,46px)">{E(p["title"])}</h1>
<img src="../img/events/{p["slug"]}.webp" alt="" style="border-radius:var(--r);width:100%;aspect-ratio:4/3;object-fit:cover;margin:22px 0 30px">
<div class="prose">{clean(p["html"])}</div></div></article>'''
    page(f'events/{p["slug"]}.html', f'{p["title"]} | Global Communications', excerpt(p["html"], 155), body, "events.html")

# ---------- locations ----------
loc = phero("Our stores", f"Nine full-service AT&amp;T stores across greater Houston, rated {AVG:.1f} stars on Google from {TOTAL_REVIEWS:,} reviews.") + f'''
<section class="band"><div class="wrap"><div class="grid">{stores_list()}</div>
<p class="meta" style="margin-top:28px">Corporate office (not a retail store): 800 Wilcrest Dr, Suite 206, Houston, TX 77042</p></div></section>'''
page("locations.html", "Store locations | Global Communications", "Find a Global Communications AT&T store in Houston, Katy, Bellaire or Pasadena.", loc, "locations.html")

# ---------- contact ----------
page("contact-us.html", "Contact us | Global Communications", "Contact Global Communications about careers or our Houston AT&T stores.",
     phero("Contact us", "We'd love to hear from you, whether you're interested in joining the team or have a question about one of our stores.") + contact_form(heading="Send us a message"), "contact-us.html")

# ---------- careers ----------
def job_btn(url, label="Apply now", k=""):
    return f'<a class="btn apply" data-role="{k}" href="{url}">{label}</a>' if url else '<span class="btn" style="background:#c9d3d9;color:var(--deep);cursor:default">Opening soon</span>'
jobs_html = "".join(f'''<article class="card job" id="{k}"><div class="body"><span class="tag">{abbr} · Full time</span><h3>{t}</h3><p>{blurb}</p>
<ul>{"".join(f"<li>{x}</li>" for x in duties)}</ul><div style="margin-top:auto;padding-top:14px">{job_btn(url, "Apply now", k)}</div></div></article>''' for k, t, abbr, url, blurb, duties in JOBS)
ladder_html = "".join(f'<li><i>{ab}</i><b>{t}</b><span>{d}</span></li>' for ab, t, d in LADDER)
steps_html = "".join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in STEPS)
faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)
car = f'''<style>
.job ul{{margin:8px 0 0;padding-left:20px;color:var(--mut)}}.job li{{margin:4px 0}}.tag{{font-size:13px;font-weight:700;color:var(--blue-d)}}
.ladder{{list-style:none;margin:36px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;position:relative}}
.ladder::before{{content:"";position:absolute;top:28px;left:12.5%;right:12.5%;height:4px;background:linear-gradient(90deg,var(--blue),var(--deep));border-radius:2px}}
.ladder li{{position:relative;text-align:center}}
.ladder i{{position:relative;z-index:1;display:grid;place-items:center;margin:0 auto 14px;width:60px;height:60px;border-radius:50%;background:var(--blue);color:#fff;font-style:normal;font-weight:700;font-size:15px;box-shadow:0 0 0 6px var(--cream)}}
.ladder li:nth-child(n+4) i{{background:var(--deep)}}.ladder li:last-child i{{font-size:14px}}
@media(max-width:820px){{.ladder{{grid-template-columns:1fr;gap:22px}}.ladder::before{{top:20px;bottom:auto;height:calc(100% - 100px);left:28px;right:auto;width:4px;height:auto;background:linear-gradient(180deg,var(--blue),var(--deep))}}.ladder li{{text-align:left;padding-left:80px;min-height:60px}}.ladder i{{position:absolute;left:0;top:0;margin:0}}}}
.corp{{margin:30px 0 0;padding:16px 20px;background:#fff;border-left:4px solid var(--deep);border-radius:8px;max-width:760px}}
.ladder b,.steps b{{display:block;font-size:17px;margin-bottom:4px}}.ladder span,.steps span{{color:var(--mut)}}
.perks{{display:grid;gap:22px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));margin-top:30px}}.perks div{{border-top:3px solid var(--blue);padding-top:14px}}.perks h3{{font-family:"Open Sans",sans-serif;font-size:18px;margin-bottom:6px}}.perks p{{color:var(--mut);margin:0}}
.dark .perks p{{color:#c7d6de}}
.steps{{list-style:none;margin:28px 0 0;padding:0;display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));counter-reset:s}}
.steps li{{counter-increment:s;padding-left:46px;position:relative}}.steps li::before{{content:counter(s);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;border:2px solid var(--blue);display:grid;place-items:center;font-weight:700;color:var(--blue-d)}}
.picker{{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(min(100%,150px),1fr));margin-top:24px}}
.pick{{font:inherit;text-align:left;cursor:pointer;background:#fff;border:2px solid var(--line);border-radius:12px;padding:12px 14px;min-height:64px;display:flex;flex-direction:column;gap:2px;color:var(--ink)}}
.pick span{{font-size:13px;color:var(--mut)}}.pick:hover{{border-color:var(--blue)}}.pick[aria-pressed=true]{{border-color:var(--blue);background:var(--blue);color:#fff}}.pick[aria-pressed=true] span{{color:#e3f6fc}}
.picked{{margin-top:16px;padding:14px 18px;border-radius:10px;background:var(--cream);font-size:15px}}
.vid{{position:relative;margin-top:26px;aspect-ratio:16/9;border-radius:var(--r);overflow:hidden;background:#000;box-shadow:0 18px 40px rgba(6,39,58,.18)}}.vid iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
details{{border-bottom:1px solid var(--line);padding:16px 0}}summary{{font-weight:700;cursor:pointer;font-size:17px}}details p{{margin:10px 0 0;color:var(--mut)}}
</style>
<section class="phero"><div class="wrap"><h1>Build a career, not just a job</h1>
<p class="lead">We're AT&amp;T's 2026 Authorized Retailer of the Year in the Houston market, and we open new stores every year. Every new store needs new leaders. We grow our own people into those roles and welcome experienced newcomers too, so wherever you're starting from, there's room to move up.</p>
<p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#openings">See open roles</a><a class="btn ghost" href="#video">Watch a day in our stores</a><a class="btn ghost" href="#path">How you grow here</a></p>
<p class="meta" style="color:#9fb3bd;margin-top:16px">Se habla español. Todas las posiciones requieren inglés y español.</p></div></section>

<section class="band" id="video"><div class="wrap" style="max-width:980px">
<h2>A day at Global Communications</h2><p class="lead">See what a day in our stores looks like, what each role earns, our benefits, and how you can move up. About 5 minutes.</p>
<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/dN_wixFmKTM?rel=0" title="A day at Global Communications, AT&amp;T Authorized Retailer" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>
<p class="meta" style="margin-top:12px">Pay figures in the video are estimates from our 2027 pay plans and are not a guarantee of pay.</p>
</div></section>

<section class="band cream" id="path"><div class="wrap">
<h2>Advancement opportunities</h2><p class="lead">Your growth doesn't depend on who you know. You know what the next step is, what it takes to get there, and who's coaching you along the way.</p>
<ol class="ladder">{ladder_html}</ol>
<p class="corp"><b>Corporate careers, too.</b> Beyond the stores, our corporate office has roles in sales operations, training, recruiting and administration, and current team members are always encouraged to apply.</p>
<div class="perks">
<div><h3>Coaching from day one</h3><p>Your store manager and district leadership work with you on the sales floor, not just in a training room.</p></div>
<div><h3>Room to grow</h3><p>Leadership roles open up as we add locations. We develop our own team members for them and also welcome experienced leaders who are new to us.</p></div>
<div><h3>Learn the business</h3><p>Move from selling to coaching to running a store, with goals and results you can see every month.</p></div>
</div></div></section>

<section class="band dark"><div class="wrap">
<h2>What you get</h2><p class="lead">Pay that rewards effort, benefits that matter, and a team that has your back.</p>
<div class="perks">
<div><h3>Uncapped commission</h3><p>Hourly pay plus monthly commission, with no limit on what you can earn.</p></div>
<div><h3>Health benefits</h3><p>Health and wellness benefits, starting after 60 days.</p></div>
<div><h3>401(k)</h3><p>Save for the future with a company 401(k) plan.</p></div>
<div><h3>Paid time off</h3><p>40 hours of paid time off a year, available after your first 90 days.</p></div>
<div><h3>50% off AT&amp;T wireless</h3><p>Half off your own AT&amp;T wireless service.</p></div>
<div><h3>Full-time, steady hours</h3><p>Full-time roles at stores open Monday to Saturday 10am–8pm, with Sunday hours that vary by store.</p></div>
</div></div></section>

<section class="band" id="openings"><div class="wrap">
<h2>Pick your store, then your role</h2><p class="lead">We have nine stores across Houston, Katy, Bellaire and Pasadena. Tap the one you'd like to work at.</p>
<div class="picker" role="group" aria-label="Choose a store">{"".join(f'<button type="button" class="pick" data-store="{s[0]}" data-addr="{s[1]}, {s[2]}" aria-pressed="false"><b>{s[0]}</b><span>{s[2].split(",")[0]}</span></button>' for s in STORES)}</div>
<div class="picked" id="picked" aria-live="polite">Tap a store above to see it here.</div>
<div class="grid" style="margin-top:28px">{jobs_html}</div></div></section>

<section class="band cream"><div class="wrap">
<h2>How hiring works</h2><p class="lead">A simple process, and we keep you updated at every step.</p>
<ol class="steps">{steps_html}</ol></div></section>

<section class="band"><div class="wrap" style="max-width:860px">
<h2>Questions</h2>{faq_html}
<p style="margin-top:30px">{job_btn(JOBS[0][3], "Apply for Retail Sales Consultant")}</p></div></section>'''
page("apply-now.html", "Careers | Global Communications", "Grow your career with Global Communications, AT&T's 2026 Authorized Retailer of the Year in Houston. Hiring bilingual Retail Sales Consultants, Assistant Store Managers and Store Managers.", car, "apply-now.html")

# ---------- legal ----------
legal = phero("Legal notice &amp; privacy", "") + f'''<section class="band"><div class="wrap prose">
<h3>Business</h3><p>Global Communications LLC<br>800 Wilcrest Dr, Suite 206, Houston, TX 77042, United States<br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h3>Authorized retailer</h3><p>Global Communications is an independent AT&amp;T Authorized Retailer. AT&amp;T, the AT&amp;T logo, FirstNet and related marks are trademarks of AT&amp;T Intellectual Property. Offers and pricing are set by AT&amp;T, are subject to change and may require credit approval and eligible plans.</p>
<h3>Privacy</h3><p>When you send us a message or request an appointment, we use your name, contact details and message only to respond to you. We don't sell your information.</p></div></section>'''
page("legal-notice.html", "Legal notice & privacy | Global Communications", "Legal notice and privacy for Global Communications LLC.", legal)

shutil.copy(os.path.join(SRC, "styles.css"), os.path.join(OUT, "styles.css"))
print("posts", len(posts), "pages", sum(len(f) for _, _, f in os.walk(OUT)))
