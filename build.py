"""Generates the 8 HTML pages. Edit SCHOOL or the content, then run: python build.py"""
SCHOOL = dict(name="Bright Future International School", tag="Inspiring Minds, Building Futures.",
    address="12 Knowledge Park Road, Your City 000000", phone="+91 00000 00000",
    email="admissions@brightfuture.example", whatsapp="910000000000")
# Swap any value for a local path such as "assets/images/campus.jpg"
U = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&w=1200&q=70"
IMG = {k: U.format(v) for k, v in dict(campus="1580582932707-520aed937b7b", classroom="1509062522246-3755977927d7",
    child="1503676260728-1c00da094a0b", books="1497633762265-9d179a990aa6", lab="1532094349884-543bc11b234d",
    sport="1461896836934-ffe607ba8211", music="1511671782779-c97d3d27a1d4", students="1522202176988-66273c2fd55f",
    event="1523050854058-8df90110c9f1", computer="1531482615713-2afd69097998").items()}
PAGES = [("index","Home"),("about","About"),("academics","Academics"),("admissions","Admissions"),
    ("facilities","Facilities"),("gallery","Gallery"),("faculty","Faculty"),("contact","Contact")]

def sec(title, body, alt=False, id=""):
    return f'<section id="{id}" class="{"alt" if alt else ""}"><div class="wrap reveal"><h2>{title}</h2>{body}</div></section>'
def cards(items):
    return '<div class="grid">' + "".join(f'<article class="card">{f"<i class=\'fa-solid fa-{i}\' aria-hidden=\'true\'></i>" if i else ""}<h3>{t}</h3><p>{d}</p></article>' for i,t,d in items) + '</div>'
def plain(*pairs): return cards([("", t, d) for t,d in pairs])
def split(title, text, img, alt=False, flip=False, id=""):
    a = f'<div><h2>{title}</h2>{text}</div>'
    b = f'<img src="{IMG[img]}" alt="{title}" loading="lazy">'
    return f'<section id="{id}" class="{"alt" if alt else ""}"><div class="wrap split reveal">{b+a if flip else a+b}</div></section>'
def rows(items): return '<ul class="list">' + "".join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a,b in items) + '</ul>'
def table(head, data):
    r = lambda c, t: "<tr>" + "".join(f"<{t}>{x}</{t}>" for x in c) + "</tr>"
    return f'<div class="table"><table>{r(head,"th")}{"".join(r(d,"td") for d in data)}</table></div>'
def field(label, name, kind="text", auto="off"):
    if kind == "textarea": c = f'<textarea name="{name}" rows="4"></textarea>'
    elif kind == "select": c = f'<select name="{name}"><option value="">Select a class</option>' + "".join(f"<option>{x}</option>" for x in ["Nursery","LKG","UKG"]+[f"Class {n}" for n in range(1,13)]) + '</select>'
    else: c = f'<input name="{name}" type="{kind}" autocomplete="{auto}">'
    return f'<label>{label}{c}<span class="err" aria-live="polite"></span></label>'
def form(button, extra=""):
    return ('<form novalidate>' + field("Parent’s name","name",auto="name") + field("Email","email","email","email")
        + field("Phone","phone","tel","tel") + extra + field("Message","message","textarea")
        + f'<button class="btn">{button}</button><small>Demo form: submissions are checked in your browser but not sent. A backend is needed to receive them.</small></form>')
def stats():
    s = [(25,"+","Years of learning"),(1800,"+","Students"),(120,"+","Teachers and staff"),(98,"%","Board pass rate")]
    return '<section class="stats"><div class="wrap grid">' + "".join(f'<div><b data-count="{n}" data-suffix="{x}">{n}{x}</b>{l}</div>' for n,x,l in s) + '</div></section>'

principal = split("From the principal", "<p>“Every child arrives curious. Our work is to protect that curiosity and give it discipline, so students leave capable, kind and ready.”</p><p><strong>Dr. Ananya Sharma</strong>, Principal</p>", "books", True, True, "principal")

slides = "".join(f'<div class="slide {"on" if n==0 else ""}" style="background-image:url({IMG[k]})"></div>' for n,k in enumerate(["campus","classroom","sport"]))
home = f'''<section class="hero">{slides}<div class="wrap"><p class="notice">Admissions open for 2027–28</p><h1>{SCHOOL["tag"]}</h1>
<p>A caring, ambitious school from Nursery to Class 12.</p><div class="row"><a class="btn" href="admissions.html#apply">Apply for Admission</a><a class="btn ghost" href="#welcome">Explore Our School</a></div>
<div class="row"><button class="icon" id="prev">‹ Previous</button><button class="icon" id="pause">Pause</button><button class="icon" id="next">Next ›</button></div></div></section>''' + (
 split("Welcome to our school", "<p>We pair strong academics with sport, the arts and service. Small mentor groups mean every student is known by name.</p><p><a class='btn' href='about.html'>Read our story</a></p>", "students", id="welcome")
 + stats()
 + sec("Why families choose us", cards([("chalkboard-user","Mentors who listen","One mentor for every 20 students, with regular parent reviews."),("flask","Learning by doing","Labs, projects and field work in every stage."),("shield-halved","A safe campus","CCTV, verified staff and tracked school buses.")]))
 + principal
 + sec("News and announcements", rows([("15 Dec","Admissions for 2027–28 are now open."),("2 Dec","Our robotics team reached the state final."),("20 Nov","The new library reading wing opened.")]))
 + sec("Upcoming events", rows([("9 Jan","Open house for new parents"),("26 Jan","Republic Day celebration"),("13 Feb","Annual science exhibition")]), True)
 + sec("What parents say", plain(("Priya M.","“My daughter now looks forward to Mondays.”"),("Rahul K.","“Teachers share honest, useful feedback.”"),("Sara A.","“Sport and study are given equal care.”"))))

about = (split("Who we are","<p>A co-educational day school serving Nursery to Class 12, built around rigorous learning and good character.</p>","campus")
 + sec("Vision and mission", plain(("Vision","Young people who think clearly and act with compassion."),("Mission","Teach well, know each child and keep families close.")), True)
 + sec("Our history", rows([("2001","Founded with 140 students."),("2009","Senior secondary classes began."),("2018","Science and computer block opened."),("2025","Sports complex completed.")]))
 + principal + sec("Our values", plain(("Curiosity","Ask better questions."),("Integrity","Do right when no one is watching."),("Respect","Listen first."),("Service","Give back to the community.")))
 + sec("Infrastructure","<p>A green campus with 48 classrooms, four laboratories, a library, auditorium and playing fields. <a href='facilities.html'>See all facilities</a>.</p>",True)
 + sec("Achievements and awards", rows([("2026","State robotics finalists"),("2025","District athletics champions"),("2024","Green Campus recognition")])))

levels = [("pre","Pre-Primary","Nursery to UKG: play, language, early numbers and motor skills."),("primary","Primary","Classes 1–5: literacy, numeracy, environmental studies and arts."),("middle","Middle school","Classes 6–8: sciences, social studies, three languages and coding."),("secondary","Secondary","Classes 9–10: board preparation with labs and career guidance."),("senior","Senior secondary","Classes 11–12: Science, Commerce and Humanities streams.")]
academics = "".join(split(t,f"<p>{d}</p>",k,n%2==1,n%2==1,i) for n,((i,t,d),k) in enumerate(zip(levels,["child","classroom","students","lab","books"]))) + (
 sec("How we teach", plain(("Inquiry","Lessons begin with a question."),("Projects","Students apply ideas to real problems."),("Feedback","Frequent low-stakes checks guide support.")))
 + sec("Curriculum","<p>A CBSE-aligned sample curriculum with continuous assessment, two term examinations and weekly art, sport and life-skills periods.</p>",True)
 + sec("Academic calendar", table(["Months","What happens"],[["April–May","Session begins, unit tests"],["June","Summer break"],["September","Half-yearly exams"],["December","Annual function, sports day"],["February–March","Final and board exams"]])))

faqs = [("When does the session begin?","The sample session begins in April."),("Is there an entrance test?","Classes 2 and above have a short, friendly assessment."),("Is transport available?","Yes, on selected city routes for an extra fee.")]
admissions = (sec("Admission process", rows([("Step 1","Send an enquiry or visit the school."),("Step 2","Submit the application with documents."),("Step 3","Attend the interaction or assessment."),("Step 4","Receive the offer and pay fees.")]))
 + sec("Eligibility", table(["Class","Age on 31 March"],[["Nursery","3 years or above"],["LKG","4 years or above"],["Class 1","6 years or above"],["Class 2–12","Previous class completed"]]),True)
 + sec("Required documents", plain(("For all","Birth certificate, photographs and address proof."),("Class 2 onwards","Transfer certificate and last report card.")))
 + sec("Sample annual fees", table(["Stage","Admission (once)","Tuition (yearly)"],[["Pre-Primary","₹15,000","₹48,000"],["Primary","₹18,000","₹60,000"],["Middle","₹20,000","₹72,000"],["Secondary","₹22,000","₹84,000"],["Senior","₹25,000","₹96,000"]])+'<p class="row"><a class="btn" href="assets/prospectus.pdf" download>Download prospectus</a></p>',True)
 + sec("Admission enquiry", form("Send enquiry", field("Class sought","grade","select")), id="apply")
 + sec("Common questions",'<div class="faq">'+"".join(f'<div><button aria-expanded="false">{q} +</button><p>{a}</p></div>' for q,a in faqs)+'</div>',True))

facilities = split("Smart classrooms","<p>Interactive displays, good daylight and flexible seating.</p>","classroom") + split("Science laboratories","<p>Separate physics, chemistry and biology benches with trained lab assistants.</p>","lab",True,True) + split("Library","<p>15,000 books, quiet reading corners and digital journals.</p>","books") + sec("Across the campus", cards([("computer","Computer laboratory","Coding and safe internet practice."),("futbol","Sports ground","Athletics, football, cricket and courts."),("bus","Transportation","GPS-tracked buses with attendants."),("music","Music and dance","Vocal, instrumental and dance training."),("video","CCTV and security","Monitored entry and visitor passes."),("kit-medical","Medical care","Infirmary with a qualified nurse.")]),True)

shots = [("campus","campus","School campus"),("child","classroom","Young learner in class"),("classroom","classroom","Classroom lesson"),("sport","sports","Athletics practice"),("music","culture","Music performance"),("event","annual","Annual celebration"),("students","campus","Students working together"),("computer","classroom","Computer session")]
gallery = sec("Life at school",'<div class="row filters">'+"".join(f'<button data-f="{k}" class="{"on" if k=="all" else ""}">{v}</button>' for k,v in [("all","All"),("campus","Campus"),("classroom","Classrooms"),("sports","Sports"),("culture","Cultural events"),("annual","Annual functions")])+'</div><div class="grid">'+"".join(f'<button class="shot" data-cat="{c}"><img src="{IMG[k]}" alt="{a}" loading="lazy"></button>' for k,c,a in shots)+'</div>') + '<dialog id="lightbox" aria-label="Image viewer"><img alt=""><p></p><button class="icon" id="lb-prev">‹ Previous</button><button class="icon" id="lb-close">Close</button><button class="icon" id="lb-next">Next ›</button></dialog>'

def people(items): return '<div class="grid">'+"".join(f'<article class="card"><div class="avatar" aria-hidden="true">{i}</div><h3>{n}</h3><p>{r}</p></article>' for i,n,r in items)+'</div>'
faculty = principal + sec("Our teachers", people([("RV","Rohan Verma","Mathematics, M.Sc., B.Ed."),("MI","Meera Iyer","English, M.A., B.Ed."),("AK","Arjun Khan","Physics, M.Sc., B.Ed."),("ND","Neha Das","Pre-Primary coordinator"),("SJ","Simon Joseph","Physical education"),("KB","Kavya Bose","Music and dance")])) + sec("Support staff", people([("PS","Pooja Singh","School counsellor"),("IA","Imran Ali","Transport manager"),("LT","Latha Thomas","School nurse")]),True)

contact = sec("Get in touch", plain(("Address",SCHOOL["address"]),("Phone",f'<a href="tel:{SCHOOL["phone"].replace(" ","")}">{SCHOOL["phone"]}</a>'),("Email",f'<a href="mailto:{SCHOOL["email"]}">{SCHOOL["email"]}</a>'),("Office hours","Monday to Saturday, 8:30 am to 3:30 pm"))) + sec("Send a message", form("Send message"),True) + sec("Find us",'<div class="map"><p>Google Maps placeholder.<br>Replace this box with your map’s “Embed” iframe.</p></div>')

BODY = dict(index=home,about=about,academics=academics,admissions=admissions,facilities=facilities,gallery=gallery,faculty=faculty,contact=contact)
BANNER = dict(about="About our school",academics="Academics",admissions="Admissions",facilities="Facilities",gallery="Gallery",faculty="Faculty and staff",contact="Contact us")
nav = "".join(f'<li><a href="{f}.html">{n}</a></li>' for f,n in PAGES)
socials = "".join(f'<a href="https://{s}.com" target="_blank" rel="noopener" aria-label="{s}"><i class="fa-brands fa-{s}"></i></a>' for s in ["facebook","instagram","youtube","linkedin"])
for f, n in PAGES:
    title = f'{n} | {SCHOOL["name"]}'
    desc = f'{BANNER.get(f,"Welcome")} at {SCHOOL["name"]}, Nursery to Class 12. {SCHOOL["tag"]}'
    banner = f'<div class="banner" style="background-image:linear-gradient(#0b1f45cc,#0b1f45cc),url({IMG["campus"]})"><div class="wrap"><h1>{BANNER[f]}</h1></div></div>' if f in BANNER else ""
    scripts = ["main"] + (["gallery"] if f=="gallery" else []) + (["forms"] if f in ("contact","admissions") else [])
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{IMG["campus"]}">
<link rel="icon" href="assets/logo/logo.svg">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/animations.css">
<link rel="stylesheet" href="css/responsive.css">
</head>
<body>
<div id="loader" aria-hidden="true"></div>
<header class="header"><nav class="wrap nav" aria-label="Main">
<a class="brand" href="index.html"><img src="assets/logo/logo.svg" alt="School logo">{SCHOOL["name"]}</a>
<ul class="menu" id="menu">{nav}</ul>
<div class="actions"><button class="icon" id="theme" aria-label="Toggle dark mode"><i class="fa-solid fa-circle-half-stroke"></i></button><button class="icon" id="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i class="fa-solid fa-bars"></i></button></div>
</nav></header>
<main>
{banner}{BODY[f]}
</main>
<footer><div class="wrap"><div class="grid">
<div><h3>{SCHOOL["name"]}</h3><p>{SCHOOL["tag"]}</p>{socials}</div>
<div><h3>Explore</h3>{"".join(f'<a href="{a}.html">{b}</a>' for a,b in PAGES)}</div>
<div><h3>Contact</h3><p>{SCHOOL["address"]}<br>{SCHOOL["phone"]}<br>{SCHOOL["email"]}</p></div>
</div><small>© 2026 {SCHOOL["name"]}. All names and figures are sample data.</small></div></footer>
<a class="float" href="https://wa.me/{SCHOOL["whatsapp"]}" target="_blank" rel="noopener" aria-label="Enquire on WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
<button class="float" id="top" aria-label="Back to top" hidden>↑</button>
<div id="toast" role="status"></div>
{"".join(f'<script src="js/{s}.js"></script>' for s in scripts)}
</body>
</html>'''
    open(f"{f}.html","w",encoding="utf-8").write(html)
