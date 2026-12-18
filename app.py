from flask import Flask, request, redirect
app = Flask(__name__)

users = {}
# alif er sathe sobar alada alada chat
chats = {}  # name -> list

def get_pic(name):
    return f"https://i.pravatar.cc/100?u={name}"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            return redirect("/")
        users[name] = "online"
        if name.lower() == "alif":
            return redirect(f"/list?me=alif")
        else:
            # sobai sudhu alif er kache jabe
            return redirect(f"/chat/alif?me={name}")
    return """
    <div style="max-width:450px;margin:auto;text-align:center;padding:50px 20px;font-family:sans-serif">
      <h1 style="color:#0084ff;font-size:40px">💬 My Messenger</h1>
      <p>Tomar Nam Likho</p>
      <form method="POST">
        <input name="name" placeholder="Tomar Nam" required style="padding:12px;width:80%;border-radius:20px;border:1px solid #ccc">
        <br><br>
        <button style="background:#0084ff;color:white;border:none;padding:12px 40px;border-radius:20px;font-size:18px">Dhuko</button>
      </form>
    </div>
    """

# SUDHU ALIF ER JONNO LIST - Alif sobar sathe kotha bolbe
@app.route("/list")
def user_list():
    me = request.args.get("me", "")
    if me.lower() != "alif":
        return redirect(f"/chat/alif?me={me}")
    html = f"""
    <div style="max-width:450px;margin:auto;font-family:sans-serif">
      <h2 style="padding:15px">👑 Chats - Alif (BOSS)</h2>
      <p style="padding:0 15px;color:gray">Jara tomake sms korse:</p>
    """
    found = False
    for name in users:
        if name.lower() == "alif": continue
        found = True
        last = chats.get(name, [])
        last_msg = last[-1][1] if last else "Notun - ekhono sms kore nai"
        html += f"""
        <a href="/chat/{name}?me=alif" style="display:flex;align-items:center;padding:12px;text-decoration:none;color:black;border-bottom:1px solid #eee">
          <img src="{get_pic(name)}" style="width:50px;height:50px;border-radius:50%">
          <div style="margin-left:12px"><b style="font-size:18px">{name}</b><br><span style="color:gray;font-size:13px">{last_msg}</span></div>
        </a>
        """
    if not found:
        html += "<p style='padding:15px'>Ekhono keu sms kore nai. Link share koro!</p>"
    html += "</div>"
    return html

@app.route("/chat/<friend>", methods=["GET", "POST"])
def private_chat(friend):
    me = request.args.get("me", "Ami")
    # Je-ee hok, chat sudhu Alif er sathe hobe
    # Jodi Alif onno karo sathe kotha bole, taile friend = oi lok
    # Jodi onno keu hoy, taile friend = alif e hobe
    if me.lower() != "alif":
        friend = "alif"
        other = me
    else:
        other = friend

    if other not in chats:
        chats[other] = []
    if request.method == "POST":
        msg = request.form.get("msg")
        if msg:
            chats[other].append((me, msg))
        return redirect(f"/chat/{friend}?me={me}")

    pic = get_pic(friend)
    html = f"""
    <div style="max-width:450px;margin:auto;background:white;min-height:100vh;display:flex;flex-direction:column;font-family:sans-serif;padding-bottom:80px">
      <div style="display:flex;align-items:center;padding:10px;box-shadow:0 1px 5px #ccc;background:white;position:sticky;top:0;z-index:10">
        <a href="/list?me={me}" style="font-size:24px;text-decoration:none;margin-right:10px">←</a>
        <img src="{pic}" style="width:45px;height:45px;border-radius:50%;object-fit:cover">
        <div style="margin-left:10px;flex:1">
          <b style="font-size:20px">{friend}</b><br>
          <span style="color:gray;font-size:13px">Active now</span>
        </div>
        <span style="font-size:22px">📞 📹 ⓘ</span>
      </div>
      <div style="flex:1;padding:15px">
        <div style="text-align:center"><img src="{pic}" style="width:90px;height:90px;border-radius:50%;object-fit:cover"></div>
        <h2 style="text-align:center;margin:5px">{friend}</h2>
        <p style="text-align:center;color:gray;font-size:13px">You're friends on My Messenger<br>Messages are end-to-end encrypted.</p>
    """
    for sender, msg in chats[other]:
        if sender.lower() == me.lower():
            html += f"""<div style="text-align:right;margin:8px 0"><div style="background:#0084ff;color:white;padding:10px 14px;border-radius:18px;display:inline-block;max-width:75%;text-align:left">{msg}</div></div>"""
        else:
            html += f"""<div style="display:flex;align-items:end;margin:8px 0"><img src="{pic}" style="width:28px;height:28px;border-radius:50%;margin-right:6px;object-fit:cover"><div style="background:#f0f0f0;padding:10px 14px;border-radius:18px;max-width:75%">{msg}</div></div>"""
    html += f"""
      </div>
      <form method="POST" style="position:fixed;bottom:0;left:0;right:0;max-width:450px;margin:auto;display:flex;padding:10px;gap:8px;align-items:center;background:white;border-top:1px solid #ddd;z-index:20">
        <input name="msg" placeholder="Message likho..." required style="flex:1;background:#f0f0f0;border:none;padding:12px 15px;border-radius:20px;outline:none;font-size:16px">
        <button style="background:#0084ff;color:white;border:none;padding:10px 18px;border-radius:20px;font-size:16px;font-weight:bold">SEND ➤</button>
      </form>
    </div>
    """
    return html

@app.route("/boss")
def boss():
    if request.args.get("pass") != "alif123":
        return "Vul password! Sudhu BOSS dhukte parbe"
    html = "<h1>👑 BOSS - Alif</h1>"
    html += f"<h2>Mot Manush: {len([x for x in users if x.lower()!='alif'])} jon tomake sms korse</h2><hr>"
    for name in users:
        if name.lower()=="alif": continue
        html += f"<p>👤 <b>{name}</b> - {len(chats.get(name,[]))} ta sms</p>"
    return html

if __name__ == "__main__":
    app.run(debug=True)
