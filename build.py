#!/usr/bin/env python3
"""Rebuild frozen CSVs from recorded source rows; no network or interpolation."""
from pathlib import Path
import csv,json,re,shutil
P=Path(__file__).resolve().parent
raw=(P/'archive/irena-pv-rows.txt').read_text()
values={}
for name in ['World','China']:
 line=re.search(r'^'+name+r'\s+(.+)$',raw,re.M).group(1)
 values[name]=[int(re.sub(r'[^0-9]','',x)) for x in re.split(r'\s{2,}',line.strip())]
 assert len(values[name])==10
world,china=values['World'],values['China']
with (P/'data/actual-capacity.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['year','region','capacity_mw','capacity_gw','source_flag'])
 for i,y in enumerate(range(2016,2026)):
  for n,v,flag in [('World',world[i],''),('China',china[i],'u'),('Rest of world',world[i]-china[i],'derived')]:
   assert v>=0
   w.writerow([y,n,v,v/1000,flag])
shutil.copyfile(P/'archive/weo2010-pv-transcription.csv',P/'data/scenarios.csv')
stats={'actual2025_gw':world[-1]/1000,'new_policies2025_gw':197,'published_ratio2025':world[-1]/1000/197,'first_published_year_above_294':next(y for y,v in zip(range(2016,2026),world) if v>294000),'first_published_year_above_748':next(y for y,v in zip(range(2016,2026),world) if v>748000),'china_share2016':china[0]/world[0]*100,'china_share2025':china[-1]/world[-1]*100,'china_net_increase2025_gw':(china[-1]-china[-2])/1000,'rest_net_increase2025_gw':((world[-1]-world[-2])-(china[-1]-china[-2]))/1000,'china_share_net_increase2025':(china[-1]-china[-2])/(world[-1]-world[-2])*100}
(P/'data/statistics.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
