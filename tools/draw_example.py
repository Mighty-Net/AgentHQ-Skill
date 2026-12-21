import cairo as c, gi, math
gi.require_version('Pango','1.0')
gi.require_version('PangoCairo','1.0')
from gi.repository import Pango as p, PangoCairo as pc
W,H=1600,900
navy='#102D41'; deep='#0B2536'; mint='#6DE0C2'; teal='#007867'; gray='#435F70'; bg='#F6F6F0'; line='#CBD9D7'; orange='#FFB760'; rust='#9B440C'; peach='#FFE6C9'; white='#FFFFFF'; ice='#DBF2EB'; sky='#E0EDF6'; blue='#265D89'
pdf=c.PDFSurface('SWDEVAgentHQ-Guide-v1.0.pdf',1200,675)
pdf.set_metadata(c.PDF_METADATA_TITLE,'SWDEVAgentHQ｜一件工作如何交給 AI 部門')
pdf.set_metadata(c.PDF_METADATA_AUTHOR,'AgentHQ')
g=c.Context(pdf);g.scale(.75,.75)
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
 if w>limit+1:print('WIDE',round(w),limit,s)
 x-=w*{'l':0,'c':.5,'r':1}[align]
 if x<0 or x+w>W or y+h/2>900:print('EDGE',s)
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
def head(n,name,title,sub):
 box(0,0,W,H,0,bg);box(0,0,W,10,0,teal)
 box(66,42,34,34,9,navy);icon(83,59,'mgr',mint,.49)
 t(114,58,'SWDEVAgentHQ',24,navy,1);t(343,59,'／  軟體開發部圖解',21,gray)
 t(1532,59,name+'       0'+str(n)+' / 04',21,teal,1,'r')
 t(65,131,title,51,navy,1,limit=1460);t(68,198,sub,26,gray,limit=1460)
def foot(s):
 path([(68,817),(1532,817)],line,2)
 t(68,852,s,22,gray,limit=1285);t(1532,852,'AgentHQ   /   1.0',20,teal,1,'r')
def end():g.show_page()
head(1,'角色分工','交辦一份工作，只要找一位主管','Owner 決定方向和授權範圍。主管安排人手、核對成果，並把需要你決定的事帶回來。')
box(68,260,427,180,24,white,line);dot(138,349,43,ice);icon(138,349,'user')
t(202,319,'你  /  Owner',31,navy,1);t(202,372,'說明目標和限制',24,gray)
path([(512,320),(768,320)],teal,4,True);t(640,292,'交辦與授權',22,teal,1,'c')
path([(768,379),(512,379)],gray,4,True);t(640,407,'成果與待決事項',22,gray,1,'c')
box(788,246,744,208,24,navy);dot(867,349,47,deep);icon(867,349,'mgr',mint,1.18)
t(949,304,'AI 部門主管',36,white,1);chip(1277,283,215,'推理強度 High 以上',mint,deep)
t(949,361,'先訂驗收條件，再依需要指派專員。',25,white)
t(949,404,'處理異常、驗收交付，統一向你回報。',25,white)
xs=[68,439,810,1181]
path([(1160,454),(1160,506)],teal,4);path([(243,506),(1356,506)],teal,4)
for i,(kind,title,s1,s2) in enumerate([('code','全端工程師','開發畫面、後端和資料庫','交付可核對的版本'),('ml','AI／ML 工程師','處理資料與模型評估','需要預測或辨識時加入'),('server','DevOps 工程師','準備環境、部署與備份','確認出錯時如何復原'),('qa','獨立 QA 工程師','先設計測試，再獨立驗證','提出證據與判定')]):
 x=xs[i];path([(x+175,506),(x+175,546)],teal,4,True)
 box(x,562,351,217,22,white if i!=3 else ice,line if i!=3 else None)
 icon(x+46,615,kind,teal,.84);t(x+84,614,title,26,navy,1,limit=260)
 t(x+24,684,s1,23,gray,limit=310);t(x+24,726,s2,23,gray,limit=310)
foot('四個專業角色按任務需要加入，彼此可以直接協作。由不同人或獨立會話核對成果，才能標示為獨立審查。');end()
head(2,'交付流程','報表少了一筆，誰會發現？','模擬交辦「請讓我匯出本月訂單，保留既有篩選條件。先給我驗收，暫時不要上線。」')
for i,(role,what,a,b,kind) in enumerate([('主管與 QA','先約定怎麼驗','測試資料有 120 筆。','匯出筆數與訂單編號','都要和畫面一致。'),('全端工程師','交付第一版','依畫面篩選條件匯出。','交出版本 v1、測試檔','與自查紀錄。'),('獨立 QA','第一輪退件','畫面顯示 120 筆，','檔案只有 119 筆，','缺少最後一筆訂單。'),('主管','核對第二輪結果','工程師修正後交 v2。','QA 重驗筆數、編號','和原有篩選，都通過。')]):
 x=68+i*377;bad=i==2;box(x,261,333,321,20,peach if bad else white,None if bad else line)
 dot(x+44,308,24,navy if not bad else rust);t(x+44,308,str(i+1),23,white,1,'c');t(x+84,307,role,23,rust if bad else teal,1)
 t(x+23,378,what,30,navy,1,limit=290)
 for j,ss in enumerate([a,b,kind]):t(x+23,447+44*j,ss,23,navy,limit=293)
 if i<3:path([(x+342,421),(x+368,421)],teal,4,True)
path([(988,583),(988,637),(611,637),(611,586)],rust,3.5,True)
box(678,607,245,56,15,bg);t(800,635,'退回原負責人修正',22,rust,1,'c')
box(68,688,1464,99,19,navy)
t(101,738,'v1',29,orange,1);t(174,738,'119 / 120',31,white,1)
path([(371,738),(482,738)],mint,4,True)
t(530,738,'v2',29,mint,1);t(600,738,'120 / 120',31,white,1)
path([(817,710),(817,765)],gray,2);icon(906,738,'ok',mint,.9);t(958,738,'主管接受 v2，仍未授權上線',30,white,1)
foot('若缺測試檔，先補證據。若確認少資料，退回修正。首次與重驗合計最多三輪，仍未通過就停止並說明。');end()
head(3,'管理傳承','換對話、換模型，還能從哪裡接手？','把部門規章和每件工作的進度保存在對話之外。每次開新工作或上下文壓縮後，先讀同一個部門入口。')
box(68,254,418,527,24,navy)
icon(130,319,'folder',mint);t(177,320,'選一個正式位置',30,white,1)
for i,(a,b) in enumerate([('私人 GitHub','規章、核准版本與工作紀錄'),('Box 或 Drive','固定文件、決策與證據連結'),('暫時沒有連線','另存交接單，下次隨案附上')]):
 y=408+i*127
 t(105,y,a,27,mint if i<2 else orange,1);t(105,y+48,b,23,white,limit=353)
 if i<2:path([(105,y+87),(449,y+87)],gray,1.6)
path([(496,514),(546,514)],teal,4,True)
box(560,254,488,527,24,white,line)
t(596,313,'00  部門入口',31,teal,1)
chip(881,293,135,'工作 R-17')
for i,(a,b) in enumerate([('現行規章','主管統一回報，QA 獨立審查'),('核准紀錄','第 2 輪通過，主管接受 v2'),('查核證據','120 筆，編號和篩選一致'),('仍有效的限制','暫時禁止上線')]):
 y=390+i*103
 path([(596,y-33),(1012,y-33)],line,1.5);t(596,y,a,21,gray,1)
 t(596,y+41,b,25,rust if i==3 else navy,1,limit=419)
path([(1059,514),(1109,514)],teal,4,True)
box(1123,254,409,527,24,ice)
icon(1181,316,'mgr',teal,.93);t(1224,315,'新會話接手',30,navy,1)
for i,(a,b) in enumerate([('先讀規章與 R-17','核對原始交辦和版本。'),('再查工作證據','確認有無上線或寄送。'),('最後才接續','只交驗收摘要，等授權。')]):
 y=408+i*127
 t(1160,y,a,26,teal,1);t(1160,y+48,b,23,navy,limit=349)
foot('把入口連結放入固定的專案指引，或每次交辦時附上。若入口讀不到，主管會先說明缺件，不憑舊摘要執行。');end()
head(4,'回報與應用','主管怎麼向你回報？','用同一個報表案例看交付結果。其他部門也可以沿用這套分工，只需換成自己的工作和驗收條件。')
box(68,246,825,535,25,white,line)
box(68,246,825,91,25,navy);box(68,298,825,39,0,navy)
icon(121,291,'mail',mint,.86);t(168,291,'主管回報範例',29,white,1);t(856,291,'對話或授權的 Email',22,mint,1,'r')
t(105,392,'R-17   訂單匯出已驗收，尚未上線',35,navy,1,limit=755)
for i,(a,b) in enumerate([('成果','v2 已匯出完整 120 筆訂單。'),('查核','獨立 QA 重驗通過，既有篩選條件保留。'),('限制','依原指示，未部署到正式環境。')]):
 y=476+i*62
 t(105,y,a,24,teal,1);t(208,y,b,24,navy,limit=652)
box(101,659,759,86,16,peach);t(130,702,'請你決定',24,rust,1);t(269,702,'是否同意安排上線時段？',26,navy,1)
t(958,286,'換成你的部門',32,navy,1)
for i,(a,b,d) in enumerate([('採購','彙整三家報價','核對規格、幣別及交期'),('行銷','撰寫新品貼文','核對產品資訊與品牌用語'),('客服','整理客訴月報','查重、核對件數及遮蔽個資')]):
 y=370+i*114
 chip(954,y-19,94,a);t(1073,y,b,27,navy,1);t(1073,y+45,d,23,gray,limit=450)
path([(958,679),(1532,679)],line,2)
t(958,721,'第一句就從這裡開始',21,teal,1)
t(958,764,'「我每週最想交給團隊的是……」',28,navy,1)
foot('以上是模擬案例。Email 需有可用連線及寄送授權。沒有獨立審查能力時，主管會註明自查或待審。');end()
pdf.finish()
