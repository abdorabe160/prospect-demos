import os, urllib.request, json
IMAGES = {
  # slug: pexels id
  "hero-frozen-mix": 5870328,
  "peas-frozen-bag": 33764646,
  "okra-fresh": 37404930,
  "green-beans": 33559597,
  "cauliflower": 7572005,
  "artichoke": 31735585,
  "mango": 16724967,
  "strawberry-frozen": 10977468,
  "mixed-vegetables": 35004661,
  "molokhia-leaves": 6653624,
  "field-egypt": 36865070,
  "harvest-field": 38668109,
  "production-line": 8877381,
  "fruit-conveyor": 32578355,
  "cold-storage": 5953713,
  "warehouse": 10697106,
  "port-containers": 13025947,
  "frost-macro": 10906581,
  "strawberry-fresh": 7674942,
  "peas-fresh": 28429439,
}
os.makedirs('/tmp/src', exist_ok=True)
for slug, pid in IMAGES.items():
    url = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=1800"
    dest = f"/tmp/src/{slug}.jpg"
    if os.path.exists(dest) and os.path.getsize(dest) > 50000:
        print("skip", slug); continue
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=45) as r, open(dest,'wb') as f:
            f.write(r.read())
        print("ok", slug, os.path.getsize(dest))
    except Exception as e:
        print("FAIL", slug, e)
