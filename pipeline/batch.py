import json,sys
from upload import up
SUF=' Unofficial fan content, not affiliated with Rockstar Games or %s. #GTA6 #GTA6Shorts #Shorts'
items=[
('b6','Her Car Went Flying Off a GTA 6 Overpass... and Kept Going #Shorts'.replace('Her','His'),'BauPenner sends his car off a Leonida overpass in GTA 6 and watches it fall (German audio). Clip by BauPenner (twitch.tv/baupenner).','BauPenner','https://www.twitch.tv/baupenner/clip/GleamingObliviousMonkeyTheThing-fdUiWSxpVxNNK3Si'),
('b4','His GTA 6 Fighter Jet Ride Was Over in Seconds #Shorts','BauPenner takes a fighter jet through a GTA 6 military base, barrel rolls, then goes out of action (German audio). Clip by BauPenner (twitch.tv/baupenner).','BauPenner','https://www.twitch.tv/baupenner/clip/ArtsyFamousWoodcockSquadGoals-SkQ46ITjyzqTGraR'),
('b5','He Bailed Out of His Car in GTA 6... and Almost Didn\'t Make It #Shorts','BauPenner bails out of his car at a GTA 6 quarry and has a close call (German audio). Clip by BauPenner (twitch.tv/baupenner).','BauPenner','https://www.twitch.tv/baupenner/clip/WimpyDullRabbitPermaSmug-rSHdT0xytM8yg_dm'),
('b2','A Street Fight Broke Out in GTA 6... and It Ended Fast #Shorts','A street fight breaks out next to a red convertible in GTA 6, with BauPenner reacting (German audio). Clip by BauPenner (twitch.tv/baupenner).','BauPenner','https://www.twitch.tv/baupenner/clip/IgnorantIgnorantCrocodileDAESuppy-Yjlca7aICOp8LGc4'),
('h3','His Bike Wipeout in GTA 6 Sent Someone Flying #Shorts','CohhCarnage wipes out on a bike in GTA 6 and sends a pedestrian flying, then apologizes. Clip by CohhCarnage (twitch.tv/cohhcarnage).','CohhCarnage','https://www.twitch.tv/cohhcarnage/clip/AbrasiveTangiblePastaOMGScoots-F6zozddMhKwUFfGP'),
]
res={}
for k,t,d,n,src in items:
    desc=d+' Original clip: '+src+' .'+SUF%(('Rockstar Games or '+n) if False else n)
    desc=d+' Original clip: '+src+' . Unofficial fan content, not affiliated with Rockstar Games or %s. #GTA6 #GTA6Shorts #Shorts'%n
    r=up('/home/sandbox/work/o_%s.mp4'%k,t,desc,['GTA 6','GTA VI','GTA6 gameplay','GTA 6 funny moments',n,'Shorts'],src)
    print(k,r,flush=True); res[k]=r
    if 'FAIL' in r or 'BLOCKED' in r: break
json.dump(res,open('/tmp/batch_res.json','w'))
