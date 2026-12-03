"""Ambil lari terbaru dari Strava -> data.js. Kunci HANYA dari environment (GitHub Secrets)."""
import os, re, sys, json, time, urllib.request, urllib.parse, urllib.error
def post(u, d):
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(u, urllib.parse.urlencode(d).encode())))
    except urllib.error.HTTPError as e:
        sys.exit(f"Strava token error {e.code}: {e.read().decode(errors='replace')}\n"
                 "Periksa GitHub Secrets STRAVA_CLIENT_ID / STRAVA_CLIENT_SECRET / STRAVA_REFRESH_TOKEN "
                 "(refresh token harus dari OAuth dengan scope activity:read_all, bukan token dari halaman API settings).")
t = post("https://www.strava.com/oauth/token", {"client_id": os.environ["STRAVA_CLIENT_ID"], "client_secret": os.environ["STRAVA_CLIENT_SECRET"], "refresh_token": os.environ["STRAVA_REFRESH_TOKEN"], "grant_type": "refresh_token"})
req = urllib.request.Request("https://www.strava.com/api/v3/athlete/activities?per_page=200", headers={"Authorization": "Bearer " + t["access_token"]})
acts = json.load(urllib.request.urlopen(req))
runs = [{"d": a["start_date_local"][:10], "km": round(a["distance"]/1000, 2), "pace": round(a["moving_time"]/(a["distance"]/1000)) if a["distance"] else 0,
         "hr": round(a["average_heartrate"]) if a.get("average_heartrate") else None, "n": a["name"]}
        for a in acts if a["sport_type"] == "Run"]
others = [{"d": a["start_date_local"][:10], "t": a["sport_type"]} for a in acts if a["sport_type"] in ("WeightTraining", "Workout", "Crossfit")]
prev = open("data.js").read()
pr = json.loads(re.search(r'"?pr"?\s*:\s*(\{[^{}]*\})', prev).group(1))
open("data.js", "w").write("window.DATA=" + json.dumps({"athlete": "Damas", "updated": time.strftime("%Y-%m-%d"), "pr": pr, "runs": runs, "others": others}, ensure_ascii=False) + ";")
