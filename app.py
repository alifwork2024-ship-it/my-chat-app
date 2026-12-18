from flask import Flask, request, jsonify
import time
app = Flask(__name__)
users = {}
chats = []

@app.route("/")
def home():
    return """
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{background:#0B0B2A;color:white;font-family:Arial;padding:15px;text-align:center}
input{width:100%;padding:12px;margin:8px 0;border-radius:10px;border:none;background:#1A1A4A;color:white}
button{width:100%;padding:12px;background:#FF00FF;color:white;border:none;border-radius:10px}
.msg{background:#2A2A5A;padding:8px;border-radius:10px;margin:5px;text-align:left}
</style></head>
<body>
<h1 style="color:#FF00FF">👑 ALIF APP 👑</h1>
<p>ALIF THA BOSS</p>
<input id="name" placeholder="Tomar Nam">
<input id="pass" type="password" placeholder="Password">
<button onclick="login()">ID BANAY DHUKO</button>
<h3>Chat</h3><div id="msgs"></div>
<input id="text" placeholder="Message likho...">
<button onclick="send()">SEND</button>
<script>
let myName="";
async function login(){myName=document.getElementById("name").value;let p=document.getElementById("pass").value;await fetch("/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name:myName,pass:p})});alert("Welcome "+myName);}
async function send(){let t=document.getElementById("text").value;await fetch("/send",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({from:myName,text:t})});document.getElementById("text").value="";}
setInterval(async()=>{let r=await fetch("/msgs");let m=await r.json();let h="";m.forEach(x=>{h+=`<div class="msg"><b>${x.from}</b><br>${x.text}</div>`});document.getElementById("msgs").innerHTML=h;},2000);
</script></body></html>
"""

@app.route("/login", methods=["POST"])
def login():
    d=request.json; users[d["name"]]=d["pass"]; return jsonify({"ok":True})
@app.route("/send", methods=["POST"])
def send():
    d=request.json; now=time.time()
    chats[:]=[c for c in chats if now-c["time"]<12*60*60]
    chats.append({"from":d["from"],"text":d["text"],"time":now})
    return jsonify({"ok":True})
@app.route("/msgs")
def get_msgs():
    now=time.time(); return jsonify([c for c in chats if now-c["time"]<12*60*60])

@app.route("/boss")
def boss():
    if request.args.get("pass") != "alif123":
        return "ভুল পাসওয়ার্ড! শুধু বস ঢুকতে পারবে"
    html = "<h1>👑 BOSS DASHBOARD</h1>"
    html += f"<h2>মোট ID: {len(users)} জন</h2>"
    html += "<hr>"
    for name, info in users.items():
        html += f"<p>👤 <b>{name}</b> - {info}</p>"
    html += f"<hr><h3>মোট মেসেজ: {len(chats)} টা</h3>"
    return html

if __name__ == "__main__":
    app.run(debug=True)
if __name__=="__main__":
