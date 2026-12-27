"""Usage: queue_add.py <epNN> <YYYY-MM-DD>  Write the Instagram/Facebook/X queue file for that New York date."""
import json,sys,os
ep,day=sys.argv[1:];R=os.path.dirname(os.path.abspath(__file__));p=f'{R}/queue/{day}.json'
if os.path.exists(p): sys.exit(f'{day} is already taken')
d=json.load(open(f'{R}/videos/{ep}.json'));B='https://raw.githubusercontent.com/spearix322/game2/claude/kind-pasteur-tycom3/studio/videos/'
json.dump(dict(video_url=f'{B}{ep}.mp4',title=d['title'],caption=d['caption'],x_text=d['x_text']),open(p,'w'),ensure_ascii=False,indent=1);print('queued',ep,day)
