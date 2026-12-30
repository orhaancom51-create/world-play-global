# WORLD PLAY - Global Gaming Arena
# Created by orhan alizadh
# Run this file with Python IDLE. Then open http://127.0.0.1:8000 in your browser.

from http.server import BaseHTTPRequestHandler, HTTPServer
import webbrowser
import threading
import os

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "8000"))

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="google-site-verification" content="cKAoVgEQvq84djZw7_3myo6g5H4f_B95aoRKAX4DHcc" />
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="WORLD PLAY - Play, compete and climb the global gaming leaderboard.">
<meta name="theme-color" content="#050817">
<title>WORLD PLAY | Global Gaming Arena</title>
<style>
:root{--bg:#050817;--panel:#09142d;--blue:#00c8ff;--purple:#8b4dff;--gold:#ffd43b;--line:#176bff}
*{box-sizing:border-box} body{margin:0;background:radial-gradient(ellipse at 50% 0%,#14265a 0,#070d20 42%,#030611 100%);color:#f5f8ff;font-family:Arial,Helvetica,sans-serif}
a{color:inherit;text-decoration:none} button{font:inherit;cursor:pointer}
.topbar{position:sticky;top:0;z-index:5;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:12px 4%;background:#050817ed;border-bottom:1px solid #087dff;box-shadow:0 5px 25px #006dff55}
.brand{font-size:clamp(22px,3vw,36px);font-weight:1000;font-style:italic;letter-spacing:1px;text-shadow:0 0 15px #00aaff}.brand span{color:var(--blue)}
nav{display:flex;gap:20px;align-items:center;flex-wrap:wrap}nav a{font-weight:bold;font-size:14px;color:#dceaff}nav a:hover{color:var(--blue)}
.user{color:var(--gold);font-weight:bold;font-size:13px;white-space:nowrap}
.hero{margin:18px auto 16px;width:92%;min-height:290px;border:1px solid #178cff;border-radius:18px;overflow:hidden;position:relative;display:grid;place-items:center;text-align:center;padding:35px 20px;background:linear-gradient(110deg,#06143c 0%,#122b68 40%,#210d50 100%);box-shadow:0 0 35px #006dff66,inset 0 0 40px #5a20ff44}
.hero:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 15% 50%,#00c8ff55,transparent 28%),radial-gradient(circle at 85% 50%,#9b37ff66,transparent 30%),linear-gradient(90deg,transparent,#ffffff08,transparent);pointer-events:none}
.hero h1{position:relative;margin:0;font-size:clamp(38px,7vw,78px);font-weight:1000;font-style:italic;letter-spacing:2px;text-shadow:0 0 12px #00aaff,3px 4px #111}.hero h1 span{color:#00c8ff}.hero p{position:relative;font-size:clamp(14px,2vw,20px);font-weight:bold;color:#e5edff}.cta{position:relative;border:0;border-radius:30px;padding:13px 30px;background:linear-gradient(90deg,#00baff,#784bff);color:white;font-weight:900;box-shadow:0 0 22px #00aaff}
.wrap{width:92%;margin:auto;display:grid;grid-template-columns:205px minmax(0,1fr) 235px;gap:14px}
.panel{background:linear-gradient(145deg,#0b1835,#060c20);border:1px solid #176bff;border-radius:14px;box-shadow:0 0 17px #005dff33;padding:14px}
.panel h2{margin:0 0 14px;color:#42d9ff;font-size:17px;text-shadow:0 0 10px #008cff}
.category{display:block;padding:9px 5px;border-bottom:1px solid #20365e;color:#dce9ff;font-size:14px}.category:hover{color:#4ce0ff}
.games{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.game{min-height:130px;border:1px solid #3b76d9;border-radius:12px;padding:15px 8px;text-align:center;background:linear-gradient(145deg,#142b5a,#10102e);transition:.2s;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:7px}
.game:hover{transform:translateY(-3px);border-color:#00d9ff;box-shadow:0 0 20px #007bff77}
.game .emoji{font-size:36px;filter:drop-shadow(0 0 8px #00bfff)}.game strong{font-size:14px}.game small{color:#aabbdc}
.rank{display:flex;justify-content:space-between;gap:8px;padding:10px 0;border-bottom:1px solid #20365e;font-size:13px}.rank:first-of-type{color:var(--gold);font-weight:bold}
.statrow{width:92%;margin:16px auto;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.stat{padding:16px 8px;text-align:center;border:1px solid #267cff;border-radius:13px;background:#08142d;box-shadow:0 0 16px #006dff33}.stat b{display:block;color:#4ce0ff;font-size:20px;margin-bottom:5px}.stat span{font-size:12px;color:#d5e1f8}
footer{text-align:center;padding:25px 10px;color:#aabbdc;border-top:1px solid #173b77;margin-top:22px;font-size:13px}
.modal{display:none;position:fixed;inset:0;z-index:10;background:#000b;place-items:center;padding:18px}.modal.show{display:grid}.modalbox{max-width:440px;width:100%;padding:22px;background:#0a1733;border:1px solid #00c8ff;border-radius:16px;box-shadow:0 0 35px #007bff88}.modalbox h2{color:#49ddff}.modalbox button{border:0;border-radius:8px;padding:10px 15px;background:#087dff;color:white;font-weight:bold}.close{float:right;background:#293b61!important}
#gameArea{margin:14px 0;padding:16px;border-radius:10px;background:#050b1b;text-align:center;min-height:100px}
@media(max-width:900px){.wrap{grid-template-columns:1fr}.games{grid-template-columns:repeat(3,1fr)}.topbar{position:relative}.rightpanel{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
@media(max-width:560px){nav{gap:10px}nav a{font-size:12px}.user{display:none}.hero{min-height:230px}.games{grid-template-columns:repeat(2,1fr)}.statrow{grid-template-columns:repeat(2,1fr)}.rightpanel{display:block}}
</style>
</head>
<body>
<header class="topbar">
  <a class="brand" href="#">WORLD <span>PLAY</span></a>
  <nav><a href="#home">HOME</a><a href="#games">GAMES</a><a href="#leaderboard">LEADERBOARD</a><a href="#rewards">REWARDS</a></nav>
  <div class="user">👑 orhan alizadh</div>
</header>
<section class="hero" id="home">
  <div>
    <h1>WORLD <span>PLAY</span></h1>
    <p>THE ULTIMATE GLOBAL GAMING ARENA</p>
    <p>PLAY WORLDWIDE · EARN POINTS · CLIMB THE RANKS</p>
    <button class="cta" onclick="openGame('Quick Challenge')">▶ PLAY NOW</button>
  </div>
</section>
<main class="wrap">
  <aside class="panel">
    <h2>🎮 GAME CATEGORIES</h2>
    <a class="category" href="#games">⚽ Sports & Football</a>
    <a class="category" href="#games">🎯 Action & Shooter</a>
    <a class="category" href="#games">🏎️ Racing</a>
    <a class="category" href="#games">🧩 Puzzle</a>
    <a class="category" href="#games">🗺️ Adventure</a>
    <a class="category" href="#games">🧠 Strategy</a>
    <a class="category" href="#games">👾 Arcade</a>
    <a class="category" href="#games">✨ More Games</a>
  </aside>
  <section class="panel" id="games">
    <h2>🔥 POPULAR GAMES</h2>
    <div class="games">
      <button class="game" onclick="openGame('Football Challenge')"><span class="emoji">⚽</span><strong>FOOTBALL</strong><small>Sports</small></button>
      <button class="game" onclick="openGame('Call of Duty Stats')"><span class="emoji">🎖️</span><strong>CALL OF DUTY</strong><small>Player stats</small></button>
      <button class="game" onclick="openGame('Speed Racer')"><span class="emoji">🏎️</span><strong>RACING</strong><small>Arcade</small></button>
      <button class="game" onclick="openGame('Space Adventure')"><span class="emoji">🚀</span><strong>SPACE ADVENTURE</strong><small>Adventure</small></button>
      <button class="game" onclick="openGame('Memory Match')"><span class="emoji">🧠</span><strong>MEMORY MATCH</strong><small>Playable mini-game</small></button>
      <button class="game" onclick="openGame('Reaction Test')"><span class="emoji">⚡</span><strong>REACTION TEST</strong><small>Playable mini-game</small></button>
      <button class="game" onclick="openGame('Puzzle Zone')"><span class="emoji">🧩</span><strong>PUZZLE ZONE</strong><small>Puzzle</small></button>
      <button class="game" onclick="openGame('Strategy Arena')"><span class="emoji">♟️</span><strong>STRATEGY ARENA</strong><small>Strategy</small></button>
      <button class="game" onclick="openGame('Arcade World')"><span class="emoji">👾</span><strong>ARCADE WORLD</strong><small>Arcade</small></button>
    </div>
  </section>
  <aside class="rightpanel">
    <section class="panel">
      <h2>🌍 GLOBAL ARENA</h2>
      <p style="font-size:13px;color:#d7e5ff">Compete, improve your score and rise through the leaderboard.</p>
      <button class="cta" style="width:100%" onclick="openGame('Global Challenge')">ENTER ARENA</button>
    </section>
    <section class="panel" id="leaderboard" style="margin-top:12px">
      <h2>🏆 TOP PLAYERS</h2>
      <div class="rank"><span>1. 👑 orhan alizadh</span><span>---</span></div>
      <div class="rank"><span>2. PlayerTwo</span><span>---</span></div>
      <div class="rank"><span>3. GamerPro</span><span>---</span></div>
      <div class="rank"><span>4. WorldPlayer</span><span>---</span></div>
      <small style="color:#9db4dc">Demo leaderboard — online scores need a server and player accounts.</small>
    </section>
  </aside>
</main>
<section class="statrow" id="rewards">
  <div class="stat"><b>🎮 1000+</b><span>Game slots planned</span></div>
  <div class="stat"><b>🌐 GLOBAL</b><span>Worldwide community</span></div>
  <div class="stat"><b>⭐ POINTS</b><span>Earn by playing</span></div>
  <div class="stat"><b>🏆 REWARDS</b><span>Future reward system</span></div>
</section>
<footer>👑 WORLD PLAY · Created by <b>orhan alizadh</b> · Play Global. Be a Legend!</footer>

<div class="modal" id="modal" onclick="if(event.target===this)closeGame()">
 <div class="modalbox">
  <button class="close" onclick="closeGame()">CLOSE ✕</button>
  <h2 id="modalTitle">Game</h2>
  <p id="modalInfo" style="color:#c8d8f5">Choose a challenge.</p>
  <div id="gameArea"></div>
  <button onclick="startMiniGame()">START / PLAY</button>
 </div>
</div>
<script>
let currentGame = "";
let points = 0;
let reactionStart = 0;
let reactionReady = false;
function openGame(name){
 currentGame=name;
 document.getElementById('modalTitle').textContent=name;
 document.getElementById('modalInfo').textContent =
  (name==='Call of Duty Stats') ? 'This section is a demo profile area. Official game stats require a supported data provider and player authorization.' :
  (name==='Football Challenge') ? 'Football game hub preview. A full football game can be added as a separate playable module.' :
  'Try a simple browser mini-challenge. This demo runs locally on your computer.';
 document.getElementById('gameArea').innerHTML='Press START / PLAY to begin.';
 document.getElementById('modal').classList.add('show');
}
function closeGame(){document.getElementById('modal').classList.remove('show')}
function startMiniGame(){
 const area=document.getElementById('gameArea');
 if(currentGame==='Reaction Test'){
  reactionReady=false; area.innerHTML='<button id="reactBtn" style="background:#8b4dff" onclick="reactionClick()">WAIT FOR GREEN...</button>';
  setTimeout(()=>{if(document.getElementById('modal').classList.contains('show')){reactionReady=true;reactionStart=performance.now();let b=document.getElementById('reactBtn');if(b){b.textContent='CLICK NOW!';b.style.background='#14b86a'}}},1200+Math.random()*2200);
 } else if(currentGame==='Memory Match'){
  const nums=['🍀','🚀','⭐','🎮']; let deck=[...nums,...nums].sort(()=>Math.random()-.5);let first=null,lock=false,matched=0;
  area.innerHTML='<p>Find all matching pairs.</p><div id="cards" style="display:grid;grid-template-columns:repeat(4,1fr);gap:7px"></div>';
  deck.forEach((v,i)=>{let b=document.createElement('button');b.textContent='?';b.style='padding:14px 4px;font-size:22px;background:#16366a;color:white;border:1px solid #00c8ff;border-radius:8px';b.onclick=()=>{if(lock||b.dataset.done)return;b.textContent=v;if(first===null){first={b,v}}else{lock=true;if(first.v===v){first.b.dataset.done='1';b.dataset.done='1';matched+=2;first=null;lock=false;if(matched===8){area.insertAdjacentHTML('beforeend','<p>Great job! +10 demo points</p>');points+=10}}else{let old=first.b;first=null;setTimeout(()=>{old.textContent='?';b.textContent='?';lock=false},650)}}};document.getElementById('cards').appendChild(b)});
 } else {
  area.innerHTML='<p>Challenge ready! This tile is a starter module. More playable games can be added here.</p>';
 }
}
function reactionClick(){
 if(!reactionReady){document.getElementById('gameArea').innerHTML='Too soon! Press START / PLAY and wait for green.';return}
 let ms=Math.round(performance.now()-reactionStart);reactionReady=false;points+=5;
 document.getElementById('gameArea').innerHTML='Your reaction time: <b style="color:#42e5ff">'+ms+' ms</b><br>+5 demo points';
}
</script>
</body>
</html>"""

class WorldPlayHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(HTML.encode("utf-8"))

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), WorldPlayHandler)
    print("WORLD PLAY server is running on port", PORT)
    if "PORT" not in os.environ:
        print("Open http://127.0.0.1:8000 in your browser.")
    print("Keep this window open. Press Ctrl+C to stop the website.")
    if "PORT" not in os.environ:
        threading.Timer(1.0, open_browser).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nWORLD PLAY stopped.")
        server.server_close()
