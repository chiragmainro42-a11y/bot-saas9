from flask import Flask, request, jsonify
import json
import os
import datetime

# ✅ CORRECT (NOT_name_)

app = Flask(__name__)

DATA_FILE = "data.json"

# ================= LOAD =================

def load_data():
if not os.path.exists(DATA_FILE):
return {"users": {}, "bots": []}
with open(DATA_FILE, "r") as f:
return json.load(f)

# ================= SAVE =================

def save_data(data):
with open(DATA_FILE, "w") as f:
json.dump(data, f, indent=4)

# ================= HOME =================

@app.route("/")
def home():
return "SERVER LIVE"

# ================= LOGIN =================

@app.route("/login", methods=["POST"])
def login():
data = load_data()
email = request.json.get("email")

```
if email not in data["users"]:
    data["users"][email] = {
        "plan": None,
        "expiry": None
    }

save_data(data)
return jsonify({"status": "ok"})
```

# ================= BUY PLAN =================

@app.route("/buy", methods=["POST"])
def buy():
data = load_data()

```
email = request.json.get("email")
plan = request.json.get("plan")

now = datetime.datetime.now()

if plan == "BASIC":
    expiry = now + datetime.timedelta(days=180)
elif plan == "PRO":
    expiry = now + datetime.timedelta(days=365)
else:
    expiry = "lifetime"

data["users"][email]["plan"] = plan
data["users"][email]["expiry"] = str(expiry)

save_data(data)
return jsonify({"status": "activated"})
```

# ================= CHECK PLAN =================

@app.route("/plan", methods=["POST"])
def plan():
data = load_data()
email = request.json.get("email")

```
user = data["users"].get(email)

if not user:
    return jsonify({"plan": None})

return jsonify({
    "plan": user["plan"],
    "expiry": user["expiry"]
})
```

# ================= ADD BOT =================

@app.route("/add_bot", methods=["POST"])
def add_bot():
data = load_data()

```
bot = request.json
data["bots"].append(bot)

save_data(data)
return jsonify({"status": "added"})
```

# ================= GET BOTS =================

@app.route("/bots")
def bots():
data = load_data()
return jsonify(data["bots"])

# ================= START =================

if **name** == "**main**":
app.run(host="0.0.0.0", port=10000)
