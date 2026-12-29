"""Rebuild the seven pages in the repository root with Python 3."""
from pathlib import Path
from html import escape
root = Path(__file__).resolve().parent
lab = 'https://sites.google.com/view/motion-control-lab'
conference = lab + '/publications/conference'
mail = 'janghokim1999@gmail.com'
github = 'https://github.com/Jangho-Kim-1999'
linkedin = 'https://www.linkedin.com/in/jangho-kim-00082b380/'
projects = [
dict(id='parallel-legs', title='Sim-to-real transfer for parallel-link legs', short='Parallel-link legs', topic='Dynamics',
lead='I analyzed the dynamics of a parallel-link leg and helped test our simulator’s torque correction on hardware.',
blurb='I traced errors in simulated torque to missing hip–knee coupling. Our correction cut torque RMSE by <b>82.1%</b> on the test rig.',
paper='Bridging the Sim-to-Real Gap in Parallel-Link Leg Mechanisms via Simulator-Side Dynamics Normalization',
authors='Jinsong Hong, Jangho Kim, Jihwan Lee, Donghyun Kim, Sehoon Oh',
venue='IEEE/ASME Transactions on Mechatronics', status='Submitted', ref=('arXiv', 'https://arxiv.org/abs/2608.01697'),
detail=[
    ('Dynamics', 'I compared the four-bar leg and its serial model in the same joint coordinates. This revealed a missing term linking hip acceleration to knee torque.'),
    ('Identification', 'I measured frequency responses to estimate motor inertia, friction and linkage inertia. We used these estimates to restore the missing torque in simulation.'),
    ('Bench test', 'I helped compare simulated angles and torques with hardware measurements. Compared with Jacobian mapping alone, our correction reduced joint-angle RMSE by <b>80.9%</b> and torque RMSE by <b>82.1%</b>.')]),
dict(id='time-step', title='Robot simulation at large time steps', short='Large time steps', topic='Dynamics',
lead='I developed a method for tuning PD gains so simulated joints reproduce hardware motion and torque at larger time steps.',
blurb='I tuned simulated PD gains using measured joint responses. Across 27 conditions, torque RMSE fell by <b>37.2%</b> on average.',
paper='The Missing Key for Sim-to-Real Transfer: Efficiency–Fidelity Trade-off in Large-Time-Step Robot Simulation and a Convex Impedance Matching Solution',
authors='Jangho Kim, Changmin Lee, Jinsong Hong, Donghyun Kim, Sehoon Oh',venue='ICRA 2027',status='Submitted',
detail=[
    ('Bench test', 'I swept the command frequency on a physical joint. At larger time steps, the simulation oscillated even when the hardware did not.'),
    ('Gain tuning', 'I used convex optimization to match the measured closed-loop response by adjusting the simulated PD gains. I kept inertia and damping fixed.'),
    ('Results', 'Across <b>27 conditions</b>, the method reduced torque RMSE by <b>37.2%</b> on average compared with retuning inertia and damping. Mean joint-angle RMSE was <b>0.61°</b>.')]),
dict(id='prime', title='Real-time software for DGIST PRIME', short='DGIST PRIME', topic='Control',
lead='I built the control GUI and ROS 2 interface for PRIME, our 25 kg, 12-joint quadruped.',
blurb='I built PRIME’s control GUI and the <b>100 Hz ROS 2</b> interface that sends operator commands to its C++ controller.',
paper='Design of DGIST PRIME: A Parallel-Linkage Quadruped Robot with Intelligent Mechanism-Aware Encoding',
authors='Jinsong Hong, Jangho Kim, Jihwan Lee, Dohoon Kim, Jaechan Lee, Sehoon Oh',venue='ICCAS 2026',ref=('Lab bibliography',conference),
detail=[
    ('Operator input', 'I routed joystick and GUI commands through a <b>100 Hz</b> ROS 2 interface on the robot.'),
    ('Integration', 'I connected the interface to our multithreaded C++ controller. Separate threads let the motors run at <b>1 kHz</b> while the walking policy updated joint targets at <b>50 Hz</b>.'),
    ('Hardware tests', 'Our team deployed the policy trained in Isaac Sim and tested rapid starts and stops with speed commands up to <b>2.5 m/s</b>.')]),
dict(id='rumble',title='RUMBLE · Heat-aware locomotion',short='RUMBLE',topic='Learning',
lead='I studied how a quadruped can shift load away from an overheating motor by changing its posture and gait.',
blurb='I studied how gait changes unload a hot motor. In simulation, the right rear knee drew <b>50% less current</b>.',
paper='RUMBLE: Reinforcement Learning-Based Risk-Aware Unified Motor-Load Balancing and Locomotion Adaptation for Thermal Endurance in Quadruped Robots',
authors='Jangho Kim, Jinsong Hong, Sehoon Oh', venue='ICCAS 2026',ref=('Lab bibliography',conference),
detail=[
    ('Policy design', 'We trained a walking policy, then fixed its weights. A second policy used motor temperatures to adjust body pitch, step frequency and ground contact time.'),
    ('One hot knee', 'When only the right rear knee started hot in simulation, it drew <b>50% less current</b> and produced <b>52.8% less RMS torque</b> than the same knee in the normal-temperature trial.'),
    ('All motors hot', 'Raising all initial temperatures from 70 °C to 110 °C reduced mean current by <b>11.4%</b>. The robot followed speed commands less accurately.')]),
dict(id='friction',title='Constraint-aware friction identification',short='Friction identification',topic='Dynamics',
lead='I co-authored a study on how the joints and transmission of a parallel leg contribute to the friction measured at its motors.',
blurb='I co-authored a study on joint and transmission friction. Our model cut hip friction torque RMSE by <b>19.36%</b>.',
paper='Constraint-Aware Friction Identification for Parallel Robot Legs: Toward More Physically Faithful Simulation',
authors='Jihwan Lee, Jangho Kim, Sehoon Oh',venue='IEEE/ASME AIM 2026',ref=('DOI','https://doi.org/10.1109/AIM65483.2026.11658308'),
detail=[
    ('Model', 'We used the linkage’s velocity constraints to express friction from the actuated joints, passive joints and transmission in motor coordinates.'),
    ('Experiment', 'We swept joint speeds from 0.01 to 2 rad/s and recorded position, velocity and torque at <b>1 kHz</b>. We then reconstructed the hip and knee friction curves.'),
    ('Results', 'Compared with a direct Stribeck fit, our model reduced hip friction torque RMSE by <b>19.36%</b>. At the knee, the two estimates differed by just 0.213 mN·m in RMSE.')]),
dict(id='imu',title='IMU bias compensation',short='IMU bias compensation',topic='Control',
lead='I combined a force observer with a Kalman filter to reduce drift in a walking robot’s estimated position and velocity.',
blurb='I used a force observer to correct accelerometer bias. In a simulated walk, position RMSE fell from <b>0.93 to 0.72 m</b>.',
paper='Robust State Estimation of Quadruped Robots via Force Observer-Based IMU Bias Compensation',
authors='Jangho Kim, Jihwan Lee, Jinsong Hong, Sehoon Oh',venue='ICCAS 2025',ref=('DOI','https://doi.org/10.23919/ICCAS66577.2025.11301365'),
detail=[
    ('Estimation', 'I used the robot’s dynamics to estimate base acceleration. The filter compared that estimate with the IMU reading to track accelerometer bias.'),
    ('Simulation', 'We tested two IMU models during a <b>60-second walk</b> in MuJoCo. We used ground-truth orientation and contact states to isolate the effect of bias.'),
    ('Results', 'With the higher-bias IMU, position RMSE fell from <b>0.934 to 0.716 m</b>. Velocity RMSE fell from 0.0824 to 0.0759 m/s.')])]
byid = {p['id']:p for p in projects}
def a(url, label):
    return f'<a href="{escape(url,quote=True)}">{label}</a>'
def img(file,alt,css=''):
    return f'<img class="{css}" src="assets/{file}" alt="{escape(alt)}" decoding="async">'
def clip(file,label,inline=False):
    attrs='data-loop loop preload="none"' if inline else 'controls preload="metadata"'
    return f'<video muted playsinline {attrs} aria-label="{escape(label)}" poster="assets/{file}.jpg" src="assets/{file}.mp4">{escape(label)}</video>'
def pair(left,right):
    return f'<div class="pair">{left}{right}</div>'
def figure(content,text,css=''):
    return f'<figure class="{css}">{content}<figcaption>{text}</figcaption></figure>'
def linkproject(k,text):
    return a(k+'.html',text)
def headline(word):
    return f'<h2 class="label">{word}</h2>'
def bench():
    return pair(img('bench.jpg','Single-joint hardware on the test bench'),img('bench-sim.jpg','The same joint in the simulator'))
def sweeps(preview=False):
    real = clip('chirp-real', 'Frequency sweep on the physical two-joint leg', preview)
    sim = clip('chirp-sim', 'Frequency sweep on the simulated leg', preview)
    if not preview:
        return pair(real, sim)
    return (f'<div class="sweeps"><div>{real}<span>Hardware</span></div>'
            f'<div>{sim}<span>Simulation</span></div></div>')
def thumb(k):
    if k=='parallel-legs':return sweeps(True)
    if k=='time-step':return bench()
    if k=='prime':return clip('quadruped-bench','PRIME on a control test stand',True)
    if k=='rumble':return img('thermal-robot.png','Body pitch of the quadruped in the RUMBLE model')
    if k=='friction':return pair(clip('linkage-cad','A moving four-bar linkage',True),clip('linkage-jump','A leg on a vertical test rig',True))
    return img('walk.jpg','Quadruped walking sequence in MuJoCo')
def projectcard(p):
    k=p['id']
    return f'''<article class="entry {k}">
      <a href="{k}.html" class="projectlink">
        <div class="shot">{thumb(k)}</div>
        <h3>{p['title']}</h3>
        <p>{p['blurb']}</p>
      </a>
    </article>'''
def citation(p,single=False):
    k=p['id']
    status=(' · '+p['status']) if 'status' in p else ''
    name=p['paper'] if single else linkproject(k,p['paper'])
    actions=[] if single else [linkproject(k,'Project')]
    if 'ref' in p: actions.append(a(p['ref'][1],p['ref'][0]))
    if not p.get('status') or k=='parallel-legs':
        actions.append(f'<details><summary>BibTeX</summary><div class="bib"><pre>{escape(bibtex(p))}</pre><button type="button" class="copy" hidden>Copy BibTeX</button></div></details>')
    authors=p['authors'].replace("Jangho Kim","<b>Jangho Kim</b>")
    return f'''<article class="citation" data-topic="{p['topic']}">
      <div class="paper-title">{name}</div>
      <div class="authors">{authors}</div>
      <div class="venue">{p['venue']}{status}</div>
      <div class="publication-links">{''.join(actions)}</div>
    </article>'''
def bibtex(p):
    auth=' and '.join('{}, {}'.format(*au.rsplit(' ',1)[::-1]) for au in p['authors'].split(', '))
    yr='2025' if p['id']=='imu' else '2026'
    conf='IEEE/ASME International Conference on Advanced Intelligent Mechatronics (AIM)' if 'AIM' in p['venue'] else 'International Conference on Control, Automation and Systems (ICCAS)'
    category='inproceedings'
    fields={'title':'{'+p['paper']+'}', 'author':auth,'year':yr}
    if p['id']=='parallel-legs':
        category='misc'
        fields.update(eprint='2608.01697',archivePrefix='arXiv',url=p['ref'][1])
    else:
        fields['booktitle']=conf
        if p['ref'][0]=='DOI':fields['doi']=p['ref'][1].split('doi.org/')[1]
    return '@'+category+'{'+auth.split(',')[0].lower()+yr+p['id'].replace('-','')+',\n'+',\n'.join('  '+k+' = {'+v+'}' for k,v in fields.items())+'\n}'

def layout(title,description,contents,home=False):
    loc='' if home else 'index.html'
    navbar=''.join(a(loc+'#'+section.lower(),section) for section in ['About','Highlights','News','Research'])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="author" content="Jangho Kim">
<meta name="theme-color" content="#fdfcf9">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css?v=2">
<script src="site.js" defer></script>
</head>
<body id="top" class="{'home' if home else 'study'}">
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="bar">
<a class="identity" href="{loc}#top"><img src="assets/mark.svg" alt="" width="40" height="28"><span>Jangho Kim</span></a>
<nav aria-label="Main">{navbar}</nav></div></header>
<main id="main">{contents}</main>
<footer><span>© Jangho Kim</span><div>{a('mailto:'+mail,'Email')}{a(github,'GitHub')}{a('Jangho-Kim-CV.pdf','CV')}{a('#top','Back to top')}</div></footer>
</body>
</html>'''
def homepage():
    cardhtml=''.join(projectcard(p) for p in projects)
    papers=''.join(citation(projects[i]) for i in [1,0,3,2,4,5])
    choices=''.join(f'<button type="button" aria-pressed="{str(t=="All").lower()}" data-filter="{t}">{t}</button>' for t in ['All','Dynamics','Control','Learning'])
    return f'''
<section id="about" class="intro" aria-labelledby="name">
  <div class="hello">
    <h1 id="name">Jangho Kim <span lang="ko">김장호</span></h1>
    <a class="email" href="mailto:{mail}">{mail}</a>
    <div class="contacts">
      {a('Jangho-Kim-CV.pdf','CV')}{a(github,'GitHub')}{a(linkedin,'LinkedIn')}
    </div>
  </div>
  <img width="443" height="583" class="portrait" src="assets/jangho-kim.jpg" alt="Jangho Kim">
  <div class="bio">
    <p>I’m a master’s student in Artificial Intelligence at <a href="https://www.dgist.ac.kr/eng/">DGIST</a>. I work with Prof. Sehoon Oh in the <a href="{lab}/home">Motion Control Lab</a>.</p>
    <p>I study sim-to-real transfer for legged robots. I use measurements from the test bench to improve robot simulations and write real-time control software for our quadruped, <a href="prime.html">PRIME</a>.</p>
  </div>
</section>
<section id="highlights" aria-labelledby="high-title">
  <div class="section-title"><h2 id="high-title" class="label">Highlights</h2><button class="motion" type="button" hidden>Pause videos</button></div>
  <div class="works">{cardhtml}</div>
</section>
<section id="news" aria-labelledby="news-title">
  <div class="section-title"><h2 id="news-title" class="label">News</h2></div>
  <ul class="news-list">
    <li><time datetime="2026-10">Oct 2026</time><span>Our papers on {linkproject('rumble','RUMBLE')} and {linkproject('prime','DGIST PRIME')} were part of ICCAS 2026 in Sapporo.</span></li>
    <li><time datetime="2026-08">Aug 2026</time><span>We shared a <a href="https://arxiv.org/abs/2608.01697">preprint</a> on modeling parallel-link legs for sim-to-real transfer.</span></li>
    <li><time datetime="2026-07">Jul 2026</time><span>Our work on {linkproject('friction','friction identification')} appeared at IEEE/ASME AIM 2026.</span></li>
    <li><time datetime="2025-11">Nov 2025</time><span>I presented our work on {linkproject('imu','IMU bias compensation')} at ICCAS in Incheon.</span></li>
    <li><time datetime="2025-08">Aug 2025</time><span>I received a master’s research fellowship from the <a href="{lab}/news">National Research Foundation of Korea</a>.</span></li>
  </ul>
</section>
<section id="research" aria-labelledby="research-title">
  <div class="section-title"><h2 id="research-title" class="label">Research</h2></div>
  <div class="filters" role="group" aria-label="Filter publications and manuscripts by topic" hidden>{choices}</div>
  <div class="paperlist">{papers}</div>
</section>
<section id="education">
  <div class="section-title">{headline("Education")}</div>
  <dl class="schools">
    <div><dt>DGIST</dt><dd>M.S. in Artificial Intelligence</dd><dd>Feb 2025 – Feb 2027 (expected)</dd></div>
    <div><dt>Chungnam National University</dt><dd>B.S. in Mechanical Engineering</dd><dd>Mar 2018 – Feb 2025</dd></div>
  </dl>
</section>'''
def heatmap():
    grids=[[42.8,41.3,42.3,31.2,31.9,30.1,17.7,15.2,14.5],[48.9,48.3,49.0,39.1,40.0,39.0,27.2,25.7,26.5],[53.2,53.4,54.2,44.4,46.0,45.5,32.7,31.9,33.0]]
    tables=''
    for ts,vec in zip([12,15,18],grids):
        rows=''
        for j,d in enumerate([4,3,2]):
            cells=''.join(f'<td style="--shade:{round(91-(v-14)*1.37)}%" class="{"ink" if v>=38 else "pale"}">{v:.1f}</td>' for v in vec[j*3:j*3+3])
            rows+=f'<tr><th scope="row">{d}</th>{cells}</tr>'
        tables+=f'<table><caption>{ts} ms</caption><thead><tr><th>K<sub>d</sub> / K<sub>p</sub></th><th>50</th><th>100</th><th>150</th></tr></thead><tbody>{rows}</tbody></table>'
    return figure('<div class="heatmaps">'+tables+'</div>','Torque RMSE reduction (%) relative to the parameter-tuning baseline. Each table uses a different time step. Columns vary the physical joint’s proportional gain, rows its derivative gain.','datafig')
def projectfigures(k):
    if k=='time-step':
        return [figure(bench(),'Single-joint test rig (left) and simulation model (right).','compare'),figure(img('timestep-method.png','Measured motor response used first for system identification and then for impedance matching.'),'I identify the physical parameters first, then tune the simulated feedback gains.'),heatmap()]
    if k=='parallel-legs':
        return [figure(sweeps(),'Separate frequency sweeps on the physical leg and its simulation model.','dual'),
        figure(img('parallel-method.png','From a parallel linkage to a corrected serial leg model and hardware deployment.'),'The simulator corrected the torque at each joint during policy training.'),
        figure(img('prime-gait.png','Five frames of PRIME during a hardware run.'),'Our team deployed the policy without fine-tuning. PRIME ran at <b>2.5 m/s</b> and jumped <b>0.4 m</b> in separate trials.')]
    if k=='prime':
        return [figure(clip('quadruped-bench','A control test with PRIME supported on a stand'),'Testing leg commands with PRIME supported on a stand.'),
        figure(img('prime.png','The twelve-joint PRIME quadruped on the lab floor.'),'DGIST PRIME on the lab floor.'),
        figure(img('prime-gait.png','Five frames of the quadruped moving across the lab.'),'A sequence from the locomotion trials on hardware.')]
    if k=='rumble':
        return [figure(img('thermal-model.png','Thermal locomotion modulator and a fixed base locomotion policy.'),'Motor temperatures feed into a high-level policy that selects posture and gait parameters.'),
        figure(img('rumble.png','Current and torque fall as initial motor temperature increases, while tracking error rises.'),'Current, RMS torque and locomotion commands across the simulated temperature sweep.'),'']
    if k=='friction':
        return [figure(pair(clip('linkage-cad','Kinematics of the parallel linkage'),clip('linkage-jump','A guided single-leg hop on a test stand')),'Linkage motion and a guided hop. We measured friction in a separate velocity sweep.','rig'),
        figure(img('chirp.png','Joint velocity commands, friction torque and sweep speed plotted against time.'),'Commanded joint velocity and measured friction torque during a sweep.','narrow'),'']
    return [figure(img('walk.jpg','A sequence of simulated quadruped positions on level ground.'),'The 60-second flat-ground walking test in MuJoCo.'),
    figure(img('imu.png','The compensated estimate stays closer to the reference height than the uncorrected estimate.'),'Base height (m) over time (s) for IMU A. Blue marks the reference, green the baseline and orange the corrected estimate.'),
    figure('<table class="errors"><thead><tr><th>IMU model</th><th>Baseline</th><th>Compensated</th></tr></thead><tbody><tr><th>A</th><td>0.8222 m</td><td>0.7161 m</td></tr><tr><th>B</th><td>0.9335 m</td><td>0.7158 m</td></tr></tbody></table>','Base position RMSE over the full walk for the two sensor models.')]
def projectpage(i,p):
    k=p['id']
    visuals=projectfigures(k)
    if k=='friction':
        visuals[0], visuals[1] = visuals[1], visuals[0]
    text=f'''<article class="content">
    <div class="crumb">{a('index.html#highlights','Highlights')} <span>/</span> {p['topic']}</div>
    <h1>{p['title']}</h1>
    <p class="lede">{p['lead']}</p>
    {visuals[0]}'''
    text+='<dl class="findings">'
    for head,para in p['detail']:
        text+=f'<div><dt>{head}</dt><dd>{para}</dd></div>'
    text+='</dl>'
    if k=='rumble':
        text+=visuals[1]
    else:
        text+=visuals[2]
        extra={'parallel-legs':'Simulation method', 'time-step':'Gain optimization method',
               'prime':'Robot photograph', 'friction':'Leg mechanism in motion', 'imu':'Base height over time'}[k]
        text+=f'<details class="supplement"><summary>{extra}</summary>{visuals[1]}</details>'
    text+='</article><section class="ref"><div class="section-title">'+headline('Related paper' if 'status' not in p else 'Manuscript')+'</div>'+citation(p,True)+'</section>'
    other=projects[(i+1)%len(projects)]
    text+=f'<nav aria-label="Project navigation" class="adjacent">{a("index.html#highlights","All projects")} {a(other["id"]+".html","Next · "+other["short"])}</nav>'
    return layout(p['title']+' — Jangho Kim',p['lead'],text)
(root/'index.html').write_text(layout('Jangho Kim — Robotics at DGIST','Sim-to-real transfer, system identification and real-time control for legged robots. Research and engineering by Jangho Kim at DGIST.',homepage(),True),encoding='utf8')
for i,p in enumerate(projects):
    (root/(p['id']+'.html')).write_text(projectpage(i,p),encoding='utf8')

