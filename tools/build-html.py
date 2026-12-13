"""Writes index.html. Optional helper: index.html is plain HTML and can be edited by hand
instead (if you do, don't re-run this script)."""
import os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def img(name, widths, w, h, alt, sizes, cls='', eager=False):
    src = lambda n: f'assets/img/{name}-{n}.webp'
    srcset = ', '.join(f'{src(n)} {n}w' for n in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{src(widths[-1])}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}>'

def cue(sec, label=None):
    t = f'{sec//60}:{sec%60:02d}'
    return f'<a class="cue" href="#film" data-seek="{sec}"><span class="cue__icon" aria-hidden="true"></span>{label or "Play from"} <time>{t}</time></a>'

def folio(n, name, total='06'):
    return f'<p class="folio"><span>{n} / {name}</span><span aria-hidden="true">KYNG / CREATIVE</span></p>'

chapters = [('top','00','Cover'),('opportunity','01','The opportunity'),('film','02','The film'),
            ('story','03','Story architecture'),('product','04','Product connection'),
            ('craft','05','Production craft'),('directions','06','What could follow'),('close','07','Closing')]
index = '\n'.join(f'        <li><a href="#{i}"><span>{n}</span>{t}</a></li>' for i,n,t in chapters)

stages = [
 ('Concept and narrative','Audience insight, campaign angle and story structure.','A blackout, seen by a child, becomes the whole brief.'),
 ('Script and visual planning','Dialogue, storyboard logic and scene-level direction.','The product is explained by a father to his son, not by a narrator listing features.'),
 ('Visual development','Character, environment and product reference planning.','Faces, wardrobe and the living room are planned to carry from shot to shot.'),
 ('AI-assisted production','Video generation, voice, sound and iterative scene refinement.','Generation is one step. Choosing, rejecting and redirecting takes judgement.'),
 ('Editing and finishing','Scene sequencing, pacing, audio integration and final delivery.','Delivered as one 1920 × 1080 film of approximately 70 seconds.'),
]
ledger = '\n'.join(f'''        <li class="stage reveal">
          <span class="stage__n" aria-hidden="true">{k:02d}</span>
          <h3>{t}</h3>
          <p>{d}</p>
          <p class="stage__note">{n}</p>
        </li>''' for k,(t,d,n) in enumerate(stages,1))

def plate(name, w, h, sec, alt):
    return f'<figure><img src="assets/img/{name}-{w}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"><figcaption><time>0:{sec:02d}</time></figcaption></figure>'

transcript = [(0,'A beautiful night'),(3,'A beautiful home'),(8,'A beautiful family'),
 (25,'Daddy, Nepa has taken the light. Why do we still have light?'),(29,'Because we have solar, my boy.'),
 (32,'It helps keep our home powered even when the grid goes off.'),(36,'Who gave us solar, Daddy?'),(40,'My son is so smart.'),
 (43,'E-sam Energy gave us solar.'),(45,'They helped us choose the right system for our home'),
 (48,'with expert installation and a price that worked for us, wow.'),(52,'Daddy, can E Sam help our neighbors get solar too?'),
 (55,'Of course, all they have to do is ask.')]
lines = '\n'.join(f'            <li><time>0:{s:02d}</time><p>{t}</p></li>' for s,t in transcript)

html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Powering the moments that matter — E-Sam Energy concept | KYNG / CREATIVE</title>
  <meta name="description" content="An independent creative case study by KYNG / CREATIVE: a story-led residential solar advertising concept for the E-Sam Energy brand. Not commissioned or endorsed by E-Sam Energy.">
  <meta name="theme-color" content="#07090c">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="KYNG / CREATIVE">
  <meta property="og:title" content="Powering the moments that matter — an independent solar advert concept">
  <meta property="og:description" content="Strategy, story and AI-assisted production for a residential solar advert. Not commissioned or endorsed by E-Sam Energy.">
  <link rel="canonical" href="https://e-sam-case-study.vercel.app/">
  <meta property="og:url" content="https://e-sam-case-study.vercel.app/">
  <meta property="og:image" content="https://e-sam-case-study.vercel.app/assets/img/og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%2307090c'/%3E%3Crect x='5' y='5' width='6' height='6' fill='%23f2a51a'/%3E%3C/svg%3E">
  <link rel="preload" href="assets/fonts/league-gothic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="css/tokens.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/components.css">
  <link rel="stylesheet" href="css/sections.css">
  <script>document.documentElement.classList.add('js')</script>
  <script src="js/main.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="masthead">
    <a class="masthead__mark" href="#top">KYNG / CREATIVE</a>
    <p class="masthead__chapter" aria-hidden="true"><span data-chapter-n>00</span> <span data-chapter-name>Cover</span></p>
    <nav aria-label="Case study chapters">
      <button class="masthead__toggle" type="button" aria-expanded="false" aria-controls="contents">Contents</button>
      <ol id="contents" class="contents">
{index}
      </ol>
    </nav>
    <span class="masthead__progress" aria-hidden="true"></span>
  </header>

  <main id="main">

    <section id="top" class="cover" data-chapter="00|Cover" aria-labelledby="cover-title">
      <div class="cover__media">
        {img('night',[800,1280,1920],1920,1080,'A residential neighbourhood at night under a full moon, windows and street lamps glowing','(max-aspect-ratio: 1/1) 180vw, 100vw',eager=True)}
      </div>
      <p class="cover__id"><span>Independent creative case study</span><span>E-Sam Energy · Residential solar</span></p>
      <div class="cover__body">
        <h1 id="cover-title" class="display cover__title"><span>Powering the</span> <span>moments that</span> <span class="lit">matter.</span></h1>
        <div class="cover__aside">
          <p>A story-led residential solar advertising concept built around a simple household truth: energy matters most in the moments we want to keep.</p>
          <div class="cover__actions">
            <a class="button" href="#film" data-seek="0"><span class="cue__icon" aria-hidden="true"></span>Watch the film</a>
            <a class="textlink" href="#opportunity">Explore the project <span aria-hidden="true">↓</span></a>
          </div>
        </div>
      </div>
      <p class="cover__disclosure">An independent concept. Not commissioned, approved or endorsed by E-Sam Energy.</p>
    </section>

    <section id="opportunity" class="opportunity section paper" data-chapter="01|The opportunity" aria-labelledby="opp-title">
      {folio('01','The creative opportunity')}
      <div class="grid">
        <h2 id="opp-title" class="display opportunity__title reveal">Make the value of solar feel <em>personal.</em></h2>
        <div class="opportunity__copy">
          <p class="lead">For a household considering solar, the story is bigger than equipment specifications.</p>
          <p>It is about comfort, continuity and greater control over everyday life. So the film leads with an evening at home. The equipment gets its close-up later.</p>
          <h3 class="kicker">The creative insight</h3>
          <p>A familiar outage becomes one simple question: why does this family’s home still have electricity when the neighbourhood goes dark?</p>
        </div>
        <figure class="opportunity__photo reveal">
          {img('family',[800,1280,1920],1920,1080,'A father, mother, young son and daughter relaxing together on a sofa in a warmly lit living room','(min-width: 900px) 66vw, 140vw')}
          <figcaption><span>A human story, grounded in a recognisable household moment.</span>{cue(8)}</figcaption>
        </figure>
      </div>
    </section>

    <section id="film" class="film section" data-chapter="02|The film" aria-labelledby="film-title">
      {folio('02','The finished film')}
      <h2 id="film-title" class="display film__title">The film</h2>
      <div class="film__stage">
        <video id="advert" controls playsinline preload="none" width="1920" height="1080" poster="assets/img/poster.jpg" aria-label="E-Sam Energy residential solar advertising concept, approximately 70 seconds, with on-screen captions">
          <source src="assets/video/esam-residential-solar.mp4" type="video/mp4">
          <p>Your browser cannot play this video. <a href="assets/video/esam-residential-solar.mp4">Download the film (MP4, 25 MB)</a>.</p>
        </video>
      </div>
      <div class="film__meta">
        <p><strong>Residential solar advertising concept</strong><br>Full HD · Approximately 70 seconds</p>
        <details class="transcript">
          <summary>Read the on-screen captions</summary>
          <ol>
{lines}
          </ol>
        </details>
      </div>
    </section>

    <section id="story" class="story" data-chapter="03|Story architecture" aria-labelledby="story-title">
      <div class="spread">
        {folio('03','Story architecture')}
        <header class="grid story__head">
          <h2 id="story-title" class="display story__title reveal">From blackout<br>to belief.</h2>
          <p class="story__intro">A short-form narrative that moves from everyday tension to reassurance, then connects the emotion to the system.</p>
        </header>

        <article class="grid beat beat--world" aria-labelledby="beat1">
          <div class="beat__text">
            <span class="beat__n" aria-hidden="true">1</span>
            <h3 id="beat1">Establish the world</h3>
            <p>A quiet residential night sets the scene. Three short captions build it: night, home, family.</p>
            <ul class="triad" aria-label="Opening captions"><li>A beautiful night.</li><li>A beautiful home.</li><li>A beautiful family.</li></ul>
            {cue(0)}
          </div>
          <figure class="beat__wide reveal">
            {img('house',[640,1100,1920],1920,1080,'A single-storey house at night with solar panels on the roof and warm light in every window','(min-width: 900px) 62vw, 100vw')}
            <figcaption>The home. <time>0:03</time></figcaption>
          </figure>
          <figure class="beat__inset reveal">
            {img('night',[800,1280,1920],1920,1080,'The wider neighbourhood at night','(min-width: 900px) 28vw, 70vw')}
            <figcaption>The neighbourhood. <time>0:00</time></figcaption>
          </figure>
        </article>

        <article class="grid beat beat--curiosity" aria-labelledby="beat2">
          <div class="beat__text">
            <span class="beat__n" aria-hidden="true">2</span>
            <h3 id="beat2">Trigger curiosity</h3>
            <p>The lights across the street go out. His own stay on. A child’s question turns a blackout into a story.</p>
          </div>
          <figure class="grid-cut" data-gridcut>
            <div class="grid-cut__frames">
              {img('window',[640,1100,1920],1920,1080,'The boy looks towards the window; houses across the street are lit','(min-width: 900px) 66vw, 100vw','grid-cut__on')}
              {img('question',[640,1100,1920],1920,832,'The boy turns from a now dark window to ask a question; the room is still lit','(min-width: 900px) 66vw, 100vw','grid-cut__off')}
            </div>
            <figcaption>
              <span>Two frames from the film: <time>0:14</time> and <time>0:25</time>.</span>
              <button type="button" class="switch" aria-pressed="false" hidden><span class="switch__track" aria-hidden="true"></span>Cut the grid</button>
            </figcaption>
          </figure>
          <blockquote class="question display reveal"><p>“Daddy, Nepa has taken the light. <span class="lit">Why do we still have light?”</span></p></blockquote>
          <p class="question__cue">{cue(25,'Hear it at')}</p>
        </article>

        <article class="grid beat beat--reveal" aria-labelledby="beat3">
          <div class="beat__text">
            <span class="beat__n" aria-hidden="true">3</span>
            <h3 id="beat3">Reveal the solution</h3>
            <p>Family dialogue introduces E-Sam naturally, as an answer rather than an announcement.</p>
            {cue(29)}
          </div>
          <figure class="beat__full reveal">
            {img('reveal',[800,1280,1920],1920,853,'The father smiles at his son as he explains, with the mother and daughter beside them','(min-width: 900px) 74vw, 140vw')}
          </figure>
          <dl class="exchange">
            <div><dt>Father</dt><dd>“Because we have solar, my boy.”</dd></div>
            <div><dt>Son</dt><dd>“Who gave us solar, Daddy?”</dd></div>
            <div><dt>Father</dt><dd>“E-sam Energy gave us solar.”</dd></div>
          </dl>
        </article>

        <p class="arc"><span>Tension</span><span>Curiosity</span><span>Reassurance</span><span>Brand invitation</span></p>
      </div>
    </section>

    <section id="product" class="product section" data-chapter="04|Product connection" aria-labelledby="product-title">
      {folio('04','Product connection')}
      <div class="grid">
        <header class="product__head">
          <h2 id="product-title" class="display reveal">Show the system.<br>Keep the story <span class="lit">human.</span></h2>
          <p>The advert moves from the family’s experience to the components behind the solution: rooftop solar panels, an inverter and battery storage.</p>
        </header>
        <figure class="part part--panels reveal">
          {img('panels',[640,1100,1536],1536,610,'Solar panels fitted to a dark tiled roof at night','(min-width: 900px) 70vw, 150vw')}
          <figcaption><b>Capture</b><span>Rooftop solar panels. The father’s answer becomes something you can see.</span></figcaption>
        </figure>
        <figure class="part part--inverter reveal">
          {img('inverter',[360,549],550,692,'A wall-mounted inverter with a lit display and cabling below','(min-width: 900px) 30vw, 70vw')}
          <figcaption><b>Convert</b><span>The inverter. A lit display signals a system at work.</span></figcaption>
        </figure>
        <figure class="part part--battery reveal">
          {img('battery',[360,599],599,496,'A floor-standing stacked battery storage unit','(min-width: 900px) 34vw, 80vw')}
          <figcaption><b>Store</b><span>Battery storage. In the story, this is why the lights stay on after dark.</span></figcaption>
        </figure>
        <div class="product__aside">
          <p class="product__story">From energy capture to conversion and stored power.</p>
          {cue(44,'See the sequence')}
          <p class="note">These are AI-assisted stills from the concept film. They do not show a verified E-Sam installation or specific product specifications.</p>
        </div>
      </div>
    </section>

    <section id="craft" class="craft section paper" data-chapter="05|Production craft" aria-labelledby="craft-title">
      {folio('05','Production craft')}
      <div class="grid">
        <h2 id="craft-title" class="display craft__title reveal">AI is the production tool.<br><em>Creative direction is the work.</em></h2>
        <p class="craft__intro">A connected workflow, from the first story decision to the final assembled film.</p>
      </div>
      <ol class="ledger">
{ledger}
      </ol>
      <div class="continuity grid">
        <header>
          <h3 class="display">Continuity, shot to shot</h3>
          <p>A story only holds if the audience believes these are the same people in the same room. Character and scene continuity is planned, then checked across separate shots.</p>
        </header>
        <div class="plates" role="group" aria-label="The son in three shots">
          <p>The son</p>
          {plate('boy-a',269,270,13,'The son, seated, looking up')}
          {plate('boy-b',420,427,14,'The son in profile')}
          {plate('boy-c',307,323,39,'The son looking towards his father')}
        </div>
        <div class="plates" role="group" aria-label="The father in three shots">
          <p>The father</p>
          {plate('dad-a',307,323,7,'The father facing forward')}
          {plate('dad-b',326,334,13,'The father smiling')}
          {plate('dad-c',326,334,39,'The father turned towards his son')}
        </div>
      </div>
    </section>

    <section id="directions" class="directions section" data-chapter="06|What could follow" aria-labelledby="dir-title">
      {folio('06','Future creative possibilities')}
      <div class="grid">
        <h2 id="dir-title" class="directions__title">One creative capability. <span>Several possible directions.</span></h2>
      </div>
      <ul class="directions__list">
        <li class="reveal"><h3 class="display">Residential</h3><p>Household-focused stories and home energy campaigns.</p><p class="status status--made">Explored in this concept</p></li>
        <li class="reveal"><h3 class="display">Commercial &amp; industrial</h3><p>Business, industrial and institutional energy narratives.</p><p class="status">Possible direction</p></li>
        <li class="reveal"><h3 class="display">Product explainers</h3><p>System explainers and product-led creative.</p><p class="status">Possible direction</p></li>
        <li class="reveal"><h3 class="display">Brand storytelling</h3><p>Awareness films, education and campaign variations.</p><p class="status">Possible direction</p></li>
      </ul>
      <p class="directions__close">The aim in each: make energy solutions easier to understand, more compelling to consider and more memorable.</p>
    </section>
  </main>

  <footer id="close" class="close section" data-chapter="07|Closing" aria-labelledby="close-title">
    <div class="grid">
      <h2 id="close-title" class="display close__title reveal">Make the story <span class="lit">matter.</span></h2>
      <div class="close__copy">
        <p>A residential solar advertising concept exploring how a human story can make an energy solution more tangible.</p>
        <p class="close__roles">Creative strategy · Storytelling · Visual direction · Continuity · AI-assisted production · Voice and sound · Editing</p>
        <p class="close__links"><a class="textlink" href="#top">Back to the beginning <span aria-hidden="true">↑</span></a><a class="textlink" href="#film" data-seek="0">Watch the film again</a></p>
      </div>
      <figure class="close__card">
        {img('endcard',[640,1100],1920,1080,'The film’s end card: E-Sam Energy logo with the line Bring reliable power home','(min-width: 900px) 34vw, 100vw')}
        <figcaption>End card, as it appears in the film.</figcaption>
      </figure>
      <p class="close__disclosure">Independent concept developed by KYNG / CREATIVE. Not commissioned, approved or endorsed by E-Sam Energy. The E-Sam Energy name and logo belong to their owner. No campaign performance data is claimed.</p>
    </div>
    <p class="close__mark display" aria-hidden="true">KYNG <span>/</span> CREATIVE</p>
  </footer>
</body>
</html>
'''
open(os.path.join(root,'index.html'),'w').write(html)
