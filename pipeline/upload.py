import sys,json,requests,os
sys.path.insert(0,os.path.expanduser('~'))
from yt_tok import token
sys.path.insert(0,os.path.expanduser('~/autopilot'))
from clipper.dedup import dedup_failures
def up(path,title,desc,tags,src):
    f=dedup_failures({'source_url':src})
    if f: return 'BLOCKED dedup: '+str(f)
    t=token()[0]
    meta={'snippet':{'title':title,'description':desc,'tags':tags,'categoryId':'20','defaultAudioLanguage':'en'},'status':{'privacyStatus':'public','selfDeclaredMadeForKids':False,'embeddable':True}}
    h={'Authorization':'Bearer '+t,'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Type':'video/mp4'}
    r=requests.post('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',headers=h,data=json.dumps(meta))
    if r.status_code!=200: return 'INIT FAIL %s %s'%(r.status_code,r.text[:300])
    u=r.headers['Location']
    r=requests.put(u,data=open(path,'rb'),headers={'Content-Type':'video/mp4'})
    if r.status_code not in (200,201): return 'UPLOAD FAIL %s %s'%(r.status_code,r.text[:300])
    return 'OK '+r.json()['id']
