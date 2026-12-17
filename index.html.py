from pathlib import Path

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Outbreak Hunter</title>
<style>
:root{--bg:#0b1220;--panel:#121d30;--panel2:#17243a;--line:#263750;--muted:#9aabc2;--text:#eef5ff;--cyan:#58d6d0;--pink:#ff6685;--gold:#f6c768;--green:#71d6a2}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 50% -20%,#1b3450 0,#0b1220 55%);color:var(--text);font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;min-height:100vh}
main{max-width:1180px;margin:auto;padding:24px 18px 42px}.top{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-bottom:18px}.brand{display:flex;align-items:center;gap:12px}.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#4ed5cc,#3886bd);display:grid;place-items:center;color:#071521;font-size:22px;font-weight:900;box-shadow:0 8px 24px #36b7bd33}.eyebrow{color:var(--cyan);font-size:11px;letter-spacing:2px;font-weight:800}.brand h1{font-size:clamp(22px,4vw,30px);margin:0;letter-spacing:-.8px}.top-actions{display:flex;gap:8px;align-items:center}.btn{border:1px solid #354963;background:#1a2a42;color:var(--text);padding:10px 14px;border-radius:11px;font-weight:700;cursor:pointer;transition:.18s}.btn:hover{filter:brightness(1.2);transform:translateY(-1px)}.btn.primary{background:var(--cyan);color:#08202a;border:0}.btn:disabled{opacity:.4;cursor:not-allowed;transform:none}
.intro{color:var(--muted);margin:0 0 18px;max-width:760px}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:14px}.stat,.panel{background:linear-gradient(145deg,#142238,#101a2b);border:1px solid #263750;border-radius:16px}.stat{padding:12px 15px}.stat small{display:block;color:var(--muted);font-size:11px;text-transform:uppercase;letter-spacing:1.2px;font-weight:800}.stat strong{display:block;font-size:24px;margin-top:3px;font-variant-numeric:tabular-nums}.stat .sub{font-size:11px;color:var(--muted);margin-top:1px}
.layout{display:grid;grid-template-columns:minmax(0,1.65fr) minmax(260px,.8fr);gap:14px}.panel{padding:16px}.panel-head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px}.panel h2{font-size:16px;margin:0}.hint{font-size:12px;color:var(--muted)}.town-wrap{position:relative;background:#0c1727;border:1px solid #263750;border-radius:13px;overflow:hidden}.town-wrap canvas{display:block;width:100%;height:auto;touch-action:manipulation}.legend{display:flex;flex-wrap:wrap;gap:13px;padding:10px 2px 0;color:var(--muted);font-size:11px}.key{display:inline-flex;align-items:center;gap:6px}.dot{width:9px;height:9px;border-radius:50%;display:inline-block}.dot.healthy{background:#5d9fbc}.dot.infected{background:var(--pink)}.dot.tested{background:var(--gold)}.side{display:flex;flex-direction:column;gap:12px}.phase{display:inline-flex;align-items:center;gap:6px;padding:5px 9px;border-radius:20px;background:#1b3c4b;color:var(--cyan);font-size:11px;font-weight:800;letter-spacing:.7px;text-transform:uppercase}.instruction{font-size:14px;color:#dbe7f7;margin:10px 0 13px}.kits{display:flex;gap:6px;margin:10px 0 14px}.kit{width:26px;height:26px;border-radius:8px;background:#244052;border:1px solid #47717d;display:grid;place-items:center;color:var(--cyan);font-size:13px}.kit.used{opacity:.2;filter:grayscale(1)}.selection{background:#0c1727;border:1px solid #263750;border-radius:11px;padding:11px;margin:10px 0;color:var(--muted);font-size:12px;min-height:55px}.selection b{color:var(--text)}.action-row{display:flex;gap:8px;flex-wrap:wrap}.action-row .btn{flex:1}.log{max-height:155px;overflow:auto;display:flex;flex-direction:column;gap:7px}.log-item{font-size:12px;color:var(--muted);padding-left:10px;border-left:2px solid #34506b}.log-item.good{border-color:var(--green)}.log-item.bad{border-color:var(--pink)}.message{border-radius:11px;padding:11px 12px;background:#102d31;border:1px solid #24575a;color:#c8f8ed;font-size:13px;margin-top:10px}.message.alert{background:#351d2a;border-color:#6b3044;color:#ffd4dd}.message.neutral{background:#17283d;border-color:#2e4966;color:#d7e9ff}.bottom{margin-top:14px;display:grid;grid-template-columns:1fr 1fr;gap:14px}.small-panel{padding:14px 16px}.small-panel p{margin:6px 0 0;color:var(--muted);font-size:12px}.small-panel strong{color:var(--text)}.result{display:none;margin-top:14px}.result.show{display:block}.result-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}.result-card{background:#0c1727;border:1px solid #2a3d57;border-radius:12px;padding:12px}.result-card h3{font-size:13px;margin:0 0 7px}.result-card strong{font-size:22px}.result-card p{font-size:12px;color:var(--muted);margin:4px 0 0}.paradox{margin-top:12px;padding:14px;border-radius:12px;background:linear-gradient(120deg,#163543,#18243a);border:1px solid #2d5962}.paradox h3{margin:0 0 5px;font-size:15px}.paradox p{margin:0;color:#d0e5ef;font-size:13px}
footer{text-align:center;color:#6f829b;font-size:11px;margin-top:18px}
@media(max-width:760px){main{padding:16px 12px 30px}.layout{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}.bottom{grid-template-columns:1fr}.panel{padding:13px}.top{align-items:flex-start}.top-actions .btn{padding:9px 10px}.result-grid{grid-template-columns:1fr 1fr}}
@media(max-width:380px){.brand{gap:8px}.logo{width:36px;height:36px}.top-actions .btn{font-size:12px}.stat strong{font-size:21px}}
</style>
</head>
<body>
<main>
  <header class="top">
    <div class="brand"><div class="logo">✚</div><div><div class="eyebrow">SOCIAL NETWORK SIMULATOR</div><h1>Outbreak Hunter</h1></div></div>
    <div class="top-actions"><button class="btn" id="restart">↻ Restart</button></div>
  </header>
  <p class="intro">A virus is moving through a town of 60 people. Use five tests to find patient zero's outbreak before half the town is infected. Two strategies. Same town. Which one gives you the edge?</p>

  <section class="stats">
    <div class="stat"><small>Town population</small><strong>60</strong><div class="sub">Connected by friendships</div></div>
    <div class="stat"><small>Infected now</small><strong id="infectedCount">1 / 60</strong><div class="sub" id="riskLabel">Outbreak just started</div></div>
    <div class="stat"><small>Test kits left</small><strong id="kitsCount">5</strong><div class="sub">Five chances per round</div></div>
    <div class="stat"><small>Days elapsed</small><strong id="daysCount">0</strong><div class="sub">One day between tests</div></div>
  </section>

  <div class="layout">
    <section class="panel">
      <div class="panel-head"><h2>Town friendship map</h2><span class="hint" id="mapHint">Tap a person to test</span></div>
      <div class="town-wrap"><canvas id="town" width="760" height="600" aria-label="Friendship network of 60 people"></canvas></div>
      <div class="legend"><span class="key"><i class="dot healthy"></i> Not infected</span><span class="key"><i class="dot infected"></i> Infected</span><span class="key"><i class="dot tested"></i> Tested negative</span><span class="key">— Friendship</span></div>
    </section>
    <aside class="side">
      <section class="panel">
        <div class="panel-head"><h2 id="roundTitle">Round 1 · Direct testing</h2><span class="phase" id="phase">Round 1 of 2</span></div>
        <p class="instruction" id="instruction">Choose any person on the map. Your test checks that exact person. Find an infected person before the outbreak reaches 30 people.</p>
        <div class="kits" id="kitIcons"></div>
        <div class="selection" id="selection"> <b>Ready when you are.</b><br>Tap any dot on the map to use a test kit.</div>
        <div class="action-row"><button class="btn primary" id="nextRound" style="display:none">Start round 2 →</button><button class="btn" id="restartSide">Restart game</button></div>
        <div id="feedback"></div>
      </section>
      <section class="panel">
        <div class="panel-head"><h2>Field notes</h2><span class="hint">Latest first</span></div>
        <div class="log" id="log"><div class="log-item">The town is ready. The virus has infected one random person.</div></div>
      </section>
    </aside>
  </div>

  <div class="bottom">
    <section class="panel small-panel"><h2>How the network works</h2><p>Most people have a handful of friends. A few are <strong>social hubs</strong> with lots of connections. Each day, infected people may pass the virus to some of their friends.</p></section>
    <section class="panel small-panel"><h2>Your mission</h2><p>Find someone who is infected using no more than <strong>5 test kits</strong>, before infections reach <strong>30 people</strong>. A negative test advances the outbreak by one day.</p></section>
  </div>

  <section class="panel result" id="result">
    <div class="panel-head"><h2>Outbreak report</h2><span class="phase">Experiment complete</span></div>
    <p class="hint">Here is how the two testing strategies compared in this simulation.</p>
    <div class="result-grid" id="resultGrid"></div>
    <div class="paradox"><h3>🧠 The friendship paradox</h3><p id="paradoxText">On average, your friends have more friends than you do. That sounds strange, but popular people appear in lots of people's friend lists, while people with few friends appear in only a few. So choosing a random person's friend tends to point you toward a well-connected person — and those hubs can be useful places to look for an outbreak.</p></div>
    <div class="action-row" style="margin-top:13px"><button class="btn primary" id="playAgain">Play again</button></div>
  </section>
  <footer>OUTBREAK HUNTER · A simplified educational simulation · Every run uses a new random town outbreak</footer>
</main>
<script>
(() => {
const N=60, MAX=5, THRESHOLD=30;
const canvas=document.getElementById('town'), ctx=canvas.getContext('2d');
const $=id=>document.getElementById(id);
let people=[], edges=[], round=1, kits=MAX, days=0, infected=new Set(), tested=new Set(), done=false, results=[], selected=null, lastTarget=null;
let positions=[];
function makeTown(){
  people=Array.from({length:N},(_,i)=>({id:i,infected:false,degree:0}));
  edges=[]; const set=new Set();
  const add=(a,b)=>{if(a===b)return;let k=Math.min(a,b)+'-'+Math.max(a,b);if(set.has(k))return;set.add(k);edges.push([Math.min(a,b),Math.max(a,b)]);people[a].degree++;people[b].degree++;};
  // A few hubs create a skewed degree distribution.
  const hubs=[2,11,19,28,37,46,54];
  for(let i=0;i<N;i++){
    for(let j=1;j<=2;j++) add(i,(i+j)%N);
    if(Math.random()<.58)add(i,Math.floor(Math.random()*N));
    if(Math.random()<.25)add(i,Math.floor(Math.random()*N));
  }
  hubs.forEach(h=>{for(let k=0;k<16;k++)add(h,Math.floor(Math.random()*N));});
  // Keep the network connected with a ring already in place.
  positions=people.map((p,i)=>{let angle=(i/N)*Math.PI*2-Math.PI/2;let radius=205+(Math.sin(i*2.4)*18);return{x:380+Math.cos(angle)*radius,y:300+Math.sin(angle)*radius};});
  infected=new Set([Math.floor(Math.random()*N)]); tested=new Set(); people.forEach(p=>p.infected=infected.has(p.id));
}
function draw(){
  ctx.clearRect(0,0,760,600);
  // soft network glow
  ctx.save();ctx.strokeStyle='rgba(86,129,163,.19)';ctx.lineWidth=1;
  edges.forEach(([a,b])=>{let p=positions[a],q=positions[b];ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();});ctx.restore();
  // hub halos
  people.forEach(p=>{if(p.degree>=15){let z=positions[p.id];ctx.beginPath();ctx.arc(z.x,z.y,13,0,Math.PI*2);ctx.fillStyle='rgba(246,199,104,.09)';ctx.fill();}});
  people.forEach(p=>{
    let z=positions[p.id],r=p.degree>=15?7.5:6;
    ctx.beginPath();ctx.arc(z.x,z.y,r+3,0,Math.PI*2);ctx.fillStyle='rgba(4,10,18,.65)';ctx.fill();
    ctx.beginPath();ctx.arc(z.x,z.y,r,0,Math.PI*2);
    ctx.fillStyle=infected.has(p.id)?'#ff6685':tested.has(p.id)?'#f6c768':'#5d9fbc';ctx.fill();
    if(selected===p.id){ctx.beginPath();ctx.arc(z.x,z.y,r+5,0,Math.PI*2);ctx.strokeStyle='#fff';ctx.lineWidth=2;ctx.stroke();}
    if(p.degree>=15){ctx.beginPath();ctx.arc(z.x,y=z.y,r+2,0,Math.PI*2);ctx.strokeStyle='rgba(246,199,104,.8)';ctx.lineWidth=1;ctx.stroke();}
  });
}
function update(){
  $('infectedCount').textContent=infected.size+' / 60';
  $('riskLabel').textContent=infected.size>=THRESHOLD?'Half the town infected!':'Outbreak '+Math.round(infected.size/N*100)+'%';
  $('kitsCount').textContent=kits;$('daysCount').textContent=days;
  $('kitIcons').innerHTML=Array.from({length:MAX},(_,i)=>`<span class="kit ${i>=kits?'used':''}">${i<kits?'✚':'·'}</span>`).join('');
  $('phase').textContent=done?'Complete':`Round ${round} of 2`;
  $('roundTitle').textContent=round===1?'Round 1 · Direct testing':'Round 2 · Friend testing';
  $('instruction').textContent=round===1?'Choose any person on the map. Your test checks that exact person. Find an infected person before the outbreak reaches 30 people.':'Choose a person on the map. The test will go to one of their friends chosen at random — not to the person you picked.';
  $('mapHint').textContent=done?'Round complete':round===1?'Tap a person to test':'Tap a person; their random friend gets tested';
  if(selected!==null&&!done){$('selection').innerHTML=`<b>Person #${selected+1}</b> selected.<br>${round===1?'Tap another person to test them.':'Their friend will be selected randomly for testing.'}`;}
  draw();
}
function log(msg,type=''){let el=document.createElement('div');el.className='log-item '+type;el.textContent=msg;$('log').prepend(el);}
function advanceDay(){
  days++;
  const newly=[];
  // Each currently infected person transmits to 1-2 of their friends.
  const spreadFrom=[...infected];
  spreadFrom.forEach(id=>{
    let friends=edges.filter(e=>e.includes(id)).map(e=>e[0]===id?e[1]:e[0]).filter(x=>!infected.has(x));
    if(friends.length){let attempts=Math.min(friends.length,Math.random()<.35?2:1);for(let j=0;j<attempts;j++){let idx=Math.floor(Math.random()*friends.length);let target=friends.splice(idx,1)[0];newly.push(target);}}
  });
  newly.forEach(id=>infected.add(id));
  people.forEach(p=>p.infected=infected.has(p.id));
  if(newly.length)log(`Day ${days}: virus spread to ${newly.length} new ${newly.length===1?'person':'people'}.`,'bad');
  else log(`Day ${days}: no new infections.`);
}
function finishRound(success,reason){
  done=true;
  let result={round,success,days,kitsUsed:MAX-kits,infected:infected.size,reason};
  results[round-1]=result;
  if(round===1){
    $('feedback').innerHTML=`<div class="message ${success?'':'alert'}">${success?'Positive test! You found an infected person.':'Round over: '+reason}</div>`;
    $('nextRound').style.display='inline-block';$('nextRound').textContent='Continue to round 2 →';
    $('selection').innerHTML='<b>Round 1 recorded.</b><br>Next, try testing a random friend of someone you choose.';
  }else{
    $('feedback').innerHTML=`<div class="message ${success?'':'alert'}">${success?'Positive test! You found an infected person.':'Round over: '+reason}</div>`;
    showReport();
  }
  update();
}
function testPerson(id,chosen){
  if(done||kits<=0)return;
  kits--;selected=chosen;lastTarget=id;
  let isPositive=infected.has(id);
  if(isPositive){
    tested.add(id);log(`Test #${id+1}: POSITIVE. You found the virus!`,'good');
    finishRound(true,'Found an infected person');return;
  }
  tested.add(id);log(`Test #${id+1}: negative.`, 'good');
  if(kits===0){finishRound(false,'All five test kits were used.');return;}
  advanceDay();
  if(infected.size>=THRESHOLD){finishRound(false,'The outbreak reached 30 infected people.');return;}
  update();
  $('selection').innerHTML=`<b>Person #${id+1} tested negative.</b><br>${round===1?'Choose your next person.':'Choose another person; one of their friends will be tested.'}`;
}
function clickTown(ev){
  if(done)return;
  const rect=canvas.getBoundingClientRect(),scaleX=760/rect.width,scaleY=600/rect.height;
  const x=(ev.clientX-rect.left)*scaleX,y=(ev.clientY-rect.top)*scaleY;
  let hit=null,dist=1e9;
  positions.forEach((p,i)=>{let d=Math.hypot(p.x-x,p.y-y);if(d<dist&&d<19){dist=d;hit=i;}});
  if(hit===null)return;
  selected=hit;
  if(round===1){testPerson(hit,hit);}
  else{
    const friends=edges.filter(e=>e.includes(hit)).map(e=>e[0]===hit?e[1]:e[0]);
    if(!friends.length)return;
    const target=friends[Math.floor(Math.random()*friends.length)];
    $('selection').innerHTML=`<b>You picked person #${hit+1}.</b><br>Their randomly chosen friend is <b>person #${target+1}</b>. Testing them…`;
    testPerson(target,hit);
  }
}
function showReport(){
  $('result').classList.add('show');
  let a=results[0],b=results[1];
  const fmt=r=>`<strong>${r.success?'Found it':'Not found'}</strong><p>${r.kitsUsed} tests used · ${r.infected} infected at the end · ${r.days} days elapsed</p>`;
  $('resultGrid').innerHTML=`<div class="result-card"><h3>Round 1 · Test anyone</h3>${fmt(a)}</div><div class="result-card"><h3>Round 2 · Test a friend's friend</h3>${fmt(b)}</div>`;
  let text='On average, a person’s friends have more friends than the person themselves. Why? People with lots of friends are connected to many different people, so they show up in lots of friend lists. People with only a few friends show up less often. Picking a random friend therefore makes you more likely to land on a social hub. Hubs have many connections, so they can be useful early-warning signals for what is happening in the network.';
  if(a.success&&!b.success)text='In this run, direct testing won. But the friendship paradox is still real: a random friend tends to be more connected than a random person. The friend strategy is a useful statistical shortcut, not a guarantee in every small, random outbreak.';
  if(!a.success&&b.success)text='In this run, friend testing found the virus while direct testing did not. That illustrates the friendship paradox: people with many friends appear in lots of friend lists, so choosing a random friend tends to land on someone more connected than a randomly chosen person. Well-connected people can be exposed to more of the network — and may give an earlier warning.';
  $('paradoxText').textContent=text;
  $('feedback').innerHTML='<div class="message neutral">Both rounds are complete. Compare the results below.</div>';
}
function startRound2(){
  round=2;kits=MAX;days=0;done=false;selected=null;lastTarget=null;tested=new Set();
  infected=new Set([Math.floor(Math.random()*N)]);people.forEach(p=>p.infected=infected.has(p.id));
  $('log').innerHTML='<div class="log-item">New outbreak seeded. Round 2 uses the same friendship network, but a fresh random starting point.</div>';
  $('feedback').innerHTML='';$('nextRound').style.display='none';$('selection').innerHTML='<b>Ready when you are.</b><br>Pick a person; one of their friends will be tested at random.';
  $('result').classList.remove('show');update();
}
function restart(){
  round=1;kits=MAX;days=0;done=false;results=[];selected=null;lastTarget=null;tested=new Set();
  makeTown();$('log').innerHTML='<div class="log-item">New town outbreak started. Tap a dot to use your first test.</div>';
  $('feedback').innerHTML='';$('nextRound').style.display='none';$('selection').innerHTML='<b>Ready when you are.</b><br>Tap any dot on the map to use a test kit.';
  $('result').classList.remove('show');update();
}
canvas.addEventListener('click',clickTown);
$('restart').addEventListener('click',restart);$('restartSide').addEventListener('click',restart);$('playAgain').addEventListener('click',restart);$('nextRound').addEventListener('click',startRound2);
makeTown();update();
})();
</script>
</body>
</html>'''
path = Path("outbreak_hunter.html")
path.write_text(html, encoding="utf-8")
print(f"Created {path} ({path.stat().st_size:,} bytes)")