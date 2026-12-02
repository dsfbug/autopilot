import json,subprocess,sys,re
sys.path.insert(0,'/home/sandbox/autopilot')
from clipper.dedup import slug_of
idx=json.load(open('/home/sandbox/autopilot/queue/published_index.json'))['entries']
creators=sys.argv[1].split(',')
out=[]
for c in creators:
    r=subprocess.run(['yt-dlp','--flat-playlist','-J','--playlist-end','25',f'https://www.twitch.tv/{c}/clips?filter=clips&range=7d'],capture_output=True,text=True)
    try: ents=json.loads(r.stdout)['entries']
    except Exception: print(c,'fail'); continue
    for e in ents:
        u=e['url']
        if slug_of(u) in idx: continue
        if not (8<=(e.get('duration') or 0)<=61): continue
        m=subprocess.run(['yt-dlp','-J','--skip-download',u],capture_output=True,text=True)
        try: d=json.loads(m.stdout)
        except Exception: continue
        cat=d.get('categories') or []
        if any('Grand Theft Auto VI' in x or 'GTA VI' in x or 'GTA 6' in x for x in cat):
            out.append(dict(url=u,creator=c,title=e.get('title'),dur=e.get('duration'),views=e.get('view_count'),cat=cat))
            print(c,u,e.get('duration'),e.get('view_count'),e.get('title'),flush=True)
json.dump(out,open('/tmp/cands2.json','w'))
