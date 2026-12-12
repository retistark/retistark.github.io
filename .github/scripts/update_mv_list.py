# 가게 TV 뮤비 재생목록 '신의주' 전곡 ID를 mv_list.json에 갱신
import json, subprocess, sys, datetime
LIST = "PLKiYNMwxXPAc"
out = subprocess.run(
    ["yt-dlp", "--flat-playlist", "--print", "id", f"https://www.youtube.com/playlist?list={LIST}"],
    capture_output=True, text=True)
ids = [l.strip() for l in out.stdout.splitlines() if len(l.strip()) == 11]
ids = list(dict.fromkeys(ids))
if len(ids) < 10:
    print("목록을 못 받아와서 그대로 둠", out.stderr[-500:]); sys.exit(0)
try:
    old = json.load(open("mv_list.json"))["ids"]
except Exception:
    old = []
if old == ids:
    print("변경 없음", len(ids)); sys.exit(0)
today = datetime.datetime.utcnow() + datetime.timedelta(hours=9)
json.dump({"list": LIST, "updated": today.strftime("%Y-%m-%d"), "ids": ids}, open("mv_list.json", "w"), ensure_ascii=False, indent=0)
print("갱신", len(old), "->", len(ids))
