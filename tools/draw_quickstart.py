import cairo as c, gi, math
import sys
from pathlib import Path
version = (Path(__file__).resolve().parents[1] / 'VERSION').read_text().strip()
gi.require_version('Pango','1.0')
gi.require_version('PangoCairo','1.0')
from gi.repository import Pango as p, PangoCairo as pc
W,H=1200,1500
navy='#102D41'; deep='#0B2536'; mint='#6DE0C2'; teal='#007867'; gray='#435F70'; bg='#F6F6F0'; line='#CBD9D7'; orange='#FFB760'; rust='#9B440C'; peach='#FFE6C9'; white='#FFFFFF'; ice='#DBF2EB'; sky='#E0EDF6'; blue='#265D89'
def color(h):g.set_source_rgb(*[int(h[i:i+2],16)/255 for i in (1,3,5)])
def box(x,y,w,h,r=20,col=white,border=None):
 r=min(r,w/2,h/2);g.new_path()
 for a,b,i in [(x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)]:g.arc(a,b,r,i*math.pi/2,(i+1)*math.pi/2)
 g.close_path();color(col);g.fill_preserve()
 if border:color(border);g.set_line_width(2);g.stroke()
 else:g.new_path()
def dot(x,y,r,col):
 g.arc(x,y,r,0,2*math.pi);color(col);g.fill()
def path(pts,col=navy,sw=3,arrow=False,dash=False):
 color(col);g.set_line_width(sw);g.set_line_cap(c.LINE_CAP_ROUND);g.set_line_join(c.LINE_JOIN_ROUND);g.set_dash([8,8] if dash else [])
 g.move_to(*pts[0])
 for pt in pts[1:]:g.line_to(*pt)
 g.stroke();g.set_dash([])
 if arrow:
  x,y=pts[-1];X,Y=pts[-2];a=math.atan2(y-Y,x-X)
  path([(x-12*math.cos(a+t),y-12*math.sin(a+t)) for t in [-.57]]+[(x,y),(x-12*math.cos(a+.57),y-12*math.sin(a+.57))],col,sw)
def t(x,y,s,sz=26,col=navy,b=0,align='l',limit=1600):
 f=p.FontDescription('Noto Sans CJK TC');f.set_absolute_size(sz*p.SCALE);f.set_weight(p.Weight.BOLD if b else p.Weight.NORMAL)
 l=pc.create_layout(g);l.set_font_description(f);l.set_text(s,-1)
 w,h=l.get_size();w/=p.SCALE;h/=p.SCALE
 if w>limit+1:raise ValueError((round(w),limit,s))
 x-=w*{'l':0,'c':.5,'r':1}[align]
 if x<0 or x+w>W or y+h/2>H:raise ValueError(s)
 g.move_to(x,y-h/2-1);color(col);pc.show_layout(g,l)
def chip(x,y,w,s,fill=ice,fg=teal):
 box(x,y,w,40,20,fill);t(x+w/2,y+20,s,21,fg,1,'c',w-12)
def icon(x,y,kind,fg=teal,r=1):
 g.save();g.translate(x,y);g.scale(r,r)
 def l(*ps):path(ps,fg,3.5)
 def circle(x,y,r):g.arc(x,y,r,0,math.pi*2);color(fg);g.set_line_width(3.5);g.stroke()
 if kind=='user':
  circle(0,-10,9);l((-17,18),(-17,12),(-11,6),(11,6),(17,12),(17,18))
 elif kind=='mgr':
  for a,b in [(0,-14),(-16,14),(16,14)]:circle(a,b,6)
  l((0,-8),(0,2),(-16,2),(-16,8));l((0,2),(16,2),(16,8))
 elif kind=='code':
  l((-11,-12),(-23,0),(-11,12));l((11,-12),(23,0),(11,12));l((5,-19),(-5,19))
 elif kind=='ml':
  for a,b in [(-15,-14),(-15,14),(16,0),(0,0)]:circle(a,b,5)
  l((-11,-10),(-4,-4));l((-11,10),(-4,4));l((5,0),(11,0))
 elif kind=='server':
  for yy in [-18,3]:
   l((-20,yy),(20,yy),(20,yy+14),(-20,yy+14),(-20,yy));dot(-12,yy+7,2.7,fg);l((3,yy+7),(12,yy+7))
 elif kind=='qa':
  circle(-4,-4,15);l((8,8),(21,21));l((-11,-4),(-6,1),(3,-9))
 elif kind=='doc':
  l((-15,-20),(5,-20),(15,-10),(15,20),(-15,20),(-15,-20));l((-7,-2),(7,-2));l((-7,8),(4,8))
 elif kind=='folder':
  l((-22,-15),(-6,-15),(0,-9),(21,-9),(21,16),(-22,16),(-22,-15));l((-22,-3),(21,-3))
 elif kind=='ok':circle(0,0,20);l((-10,0),(-3,7),(11,-7))
 elif kind=='mail':
  l((-22,-15),(22,-15),(22,15),(-22,15),(-22,-15),(0,2),(22,-15))
 g.restore()
def page(scale,filename):
 global g
 surface=c.ImageSurface(c.FORMAT_RGB24,int(W*scale),int(H*scale))
 g=c.Context(surface);g.scale(scale,scale)
 box(0,0,W,H,0,bg)
 box(0,0,W,336,0,navy)
 box(65,53,57,57,15,mint);icon(93,81,'mgr',navy,.84)
 t(140,81,'AgentHQ',38,white,1);t(1130,81,'快速上手    /    v' + version,29,mint,1,'r')
 t(62,184,'用網頁版，建立你的 AI 部門',72,white,1,limit=1070)
 t(68,269,'你只跟一位 AI 主管說需求，主管負責分工、核對與回報。',34,mint,0,limit=1070)
 def title(y,n,s):
  dot(97,y,31,teal);t(97,y,str(n),35,white,1);t(157,y,s,44,navy,1,limit=974)
 path([(97,422),(97,919)],line,4)
 title(419,1,'把 AgentHQ 的 ZIP 檔上傳到 AI 對話')
 t(157,492,'讀不到 ZIP？解壓縮後，只上傳 SKILL.md 就好。',36,gray,limit=994)
 title(601,2,'貼上這句話，讓主管帶你開始')
 box(156,660,976,171,26,ice)
 box(156,687,8,116,4,teal)
 t(201,712,'請依附件幫我建立 AI 部門，',43,teal,1,limit=898)
 t(201,775,'先問我最想交給團隊的工作。',43,teal,1,limit=898)
 title(919,3,'說出一件日常工作，確認分工')
 t(157,994,'例如「每週把會議紀錄整理成待辦清單，',36,gray,limit=982)
 t(157,1051,'列出負責人和期限，先給我看，不要寄信。」',36,gray,limit=982)
 box(65,1120,1070,132,23,navy)
 icon(132,1186,'doc',mint,1.25)
 t(193,1159,'換對話前，記得存好 AI 主管給你的交接單。',37,white,1,limit=913)
 t(193,1215,'下次附上交接單和 Skill，就能從上次進度接手。',33,mint,limit=914)
 t(66,1318,'Lv.1   網頁版就能開始',37,teal,1)
 t(1133,1318,'進階功能依平台支援與授權而定。',29,gray,0,'r',592)
 path([(67,1366),(1132,1366)],line,2)
 t(68,1427,'Lv.2   桌面版',32,navy,1);t(294,1427,'常用本機檔案',32,gray)
 path([(588,1400),(588,1452)],line,3)
 t(641,1427,'Lv.3   雲端任務',32,navy,1);t(899,1427,'背景執行工作',32,gray)
 surface.write_to_png(filename)
page(1.5,sys.argv[1])
