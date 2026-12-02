import requests,glob
def rd(p): return open(glob.glob(p)[0]).read().strip()
c=glob.glob('/home/sandbox/.vault/youtube-api-oauth-client-autopilot-personal*')[0]
r=glob.glob('/home/sandbox/.vault/youtube-api-refresh-token-autopilot-personal*')[0]
def token():
    x=requests.post('https://oauth2.googleapis.com/token',data=dict(client_id=open(c+'/username').read().strip(),client_secret=open(c+'/password').read().strip(),refresh_token=open(r+'/password').read().strip(),grant_type='refresh_token'))
    j=x.json(); return j.get('access_token'),j.get('scope'),x.status_code,j.get('error')
if __name__=='__main__':
    t,s,sc,e=token(); print(sc,s,e)
    if t:
        y=requests.get('https://www.googleapis.com/youtube/v3/videos',params=dict(part='snippet',id='Z5x53cmrk6g'),headers={'Authorization':'Bearer '+t})
        print(y.status_code); j=y.json()
        if 'items' in j and j['items']: print(j['items'][0]['snippet']['title']);print(j['items'][0]['snippet']['description']);print(j['items'][0]['snippet'].get('tags'))
        else: print(str(j)[:300])
