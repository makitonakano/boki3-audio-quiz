import datetime, json, os, sys, urllib.request

START = datetime.date(2026, 12, 19)
FIRST_DAY = 2
BASE = os.environ["BASE_URL"]
TOKEN = os.environ["LINE_TOKEN"]

today = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date()
if len(sys.argv) > 1:
    n = int(sys.argv[1])
else:
    n = FIRST_DAY + (today - START).days
man = json.load(open("audio/manifest.json"))
item = man.get(str(n))
if not item:
    print("no audio for day", n)
    sys.exit(0)
body = {"messages": [
    {"type": "text", "text": f"簿記3級 音声クイズ {n}日目（{item['theme']}）"},
    {"type": "audio", "originalContentUrl": f"{BASE}/audio/{item['file']}", "duration": item["ms"]},
]}
req = urllib.request.Request("https://api.line.me/v2/bot/message/broadcast", data=json.dumps(body).encode(),
                             headers={"Content-Type": "application/json", "Authorization": f"Bearer {TOKEN}"}, method="POST")
print(urllib.request.urlopen(req).status, n)
