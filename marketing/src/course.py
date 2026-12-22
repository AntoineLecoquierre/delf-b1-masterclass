# Builds the Payhip images for the self-paced course (€79).
# Same palette and type as the plan images, but the hero number counts the
# course's own material rather than coaching sessions.
import io, os
D = os.path.dirname(os.path.abspath(__file__))

FONTS = """
@font-face{font-family:PF;src:url(font6.ttf);font-weight:700;}
@font-face{font-family:PF;src:url(font7.ttf);font-weight:800;}
@font-face{font-family:PF;src:url(font5.ttf);font-weight:700;font-style:italic;}
@font-face{font-family:IN;src:url(font4.ttf);font-weight:400;}
@font-face{font-family:IN;src:url(font3.ttf);font-weight:500;}
@font-face{font-family:IN;src:url(font2.ttf);font-weight:600;}
@font-face{font-family:IN;src:url(font1.ttf);font-weight:700;}
"""

MODS = ['The exam blueprint', 'Listening', 'Reading', 'Writing', 'Speaking']

def mods(cls):
    return '<ol class="%s">%s</ol>' % (cls, ''.join(
        '<li><span>%d</span>%s</li>' % (i + 1, m) for i, m in enumerate(MODS)))

LAND = """<!doctype html><meta charset="utf-8"><style>%(fonts)s
*{margin:0;padding:0;box-sizing:border-box;}
body{width:1600px;height:900px;overflow:hidden;background:#0c2a2a;font-family:IN;
 display:grid;grid-template-columns:560px 1fr;align-items:center;gap:96px;padding:0 100px;position:relative;}
body::before{content:"";position:absolute;inset:0;
 background:radial-gradient(1000px 680px at 22%% 44%%, rgba(212,180,99,.16), transparent 62%%);}
.left{position:relative;}
.mods{list-style:none;display:grid;gap:14px;}
.mods li{display:flex;align-items:center;gap:20px;background:rgba(246,241,228,.05);border:1px solid rgba(212,180,99,.22);
 border-radius:18px;padding:18px 22px;font-size:27px;font-weight:600;color:#f6f1e4;}
.mods span{width:50px;height:50px;border-radius:13px;background:#d4b463;color:#0c2a2a;display:flex;align-items:center;justify-content:center;
 font-family:PF;font-weight:800;font-size:26px;flex:none;}
.right{position:relative;}
.eyebrow{font-size:19px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#d4b463;}
h1{font-family:PF;font-weight:800;font-size:92px;line-height:1.02;color:#f6f1e4;letter-spacing:-.022em;margin-top:24px;}
.sub{font-family:PF;font-style:italic;font-weight:700;font-size:33px;color:#a9bfb6;margin-top:22px;line-height:1.3;}
.nums{display:flex;gap:44px;margin-top:44px;}
.nums div{font-size:19px;color:#a9bfb6;font-weight:500;line-height:1.3;}
.nums b{display:block;font-family:PF;font-weight:800;font-size:62px;color:#d4b463;line-height:1;margin-bottom:8px;}
.foot{margin-top:50px;display:flex;align-items:center;gap:18px;}
.pill{font-size:17px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#0c2a2a;background:#d4b463;padding:11px 22px;border-radius:100px;}
.site{font-size:19px;color:#8aa39a;}
</style>
<div class="left">%(mods)s</div>
<div class="right">
  <div class="eyebrow">Self-paced · explained in English</div>
  <h1>The Complete<br>DELF B1 Course</h1>
  <div class="sub">Every part of the exam, decoded.</div>
  <div class="nums">
    <div><b>5</b>video<br>modules</div>
    <div><b>7</b>PDF<br>workbooks</div>
    <div><b>6</b>audio<br>files</div>
    <div><b>∞</b>lifetime<br>access</div>
  </div>
  <div class="foot"><span class="pill">€79 · one payment</span><span class="site">delfmasterclass.com</span></div>
</div>"""

SQ = """<!doctype html><meta charset="utf-8"><style>%(fonts)s
*{margin:0;padding:0;box-sizing:border-box;}
body{width:1200px;height:1200px;overflow:hidden;background:#0c2a2a;font-family:IN;
 display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:0 100px;position:relative;}
body::before{content:"";position:absolute;inset:0;
 background:radial-gradient(880px 760px at 50%% 38%%, rgba(212,180,99,.17), transparent 64%%);}
.w{position:relative;width:100%%;}
.eyebrow{font-size:22px;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:#d4b463;}
h1{font-family:PF;font-weight:800;font-size:104px;line-height:1.02;color:#f6f1e4;letter-spacing:-.022em;margin-top:30px;}
.sub{font-family:PF;font-style:italic;font-weight:700;font-size:38px;color:#a9bfb6;margin-top:24px;}
.nums{display:flex;justify-content:center;gap:58px;margin-top:70px;}
.nums div{font-size:23px;color:#a9bfb6;font-weight:500;line-height:1.3;}
.nums b{display:block;font-family:PF;font-weight:800;font-size:96px;color:#d4b463;line-height:1;margin-bottom:10px;}
.foot{margin-top:76px;display:flex;align-items:center;justify-content:center;gap:20px;}
.pill{font-size:21px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#0c2a2a;background:#d4b463;padding:14px 28px;border-radius:100px;}
.site{font-size:22px;color:#8aa39a;}
</style>
<div class="w">
  <div class="eyebrow">Self-paced · explained in English</div>
  <h1>The Complete<br>DELF B1 Course</h1>
  <div class="sub">Every part of the exam, decoded.</div>
  <div class="nums">
    <div><b>5</b>video<br>modules</div>
    <div><b>7</b>PDF<br>workbooks</div>
    <div><b>6</b>audio<br>files</div>
    <div><b>∞</b>lifetime<br>access</div>
  </div>
  <div class="foot"><span class="pill">€79 · one payment</span><span class="site">delfmasterclass.com</span></div>
</div>"""

ctx = dict(fonts=FONTS, mods=mods('mods'))
io.open(os.path.join(D, 'course-product.html'), 'w', encoding='utf-8').write(LAND % ctx)
io.open(os.path.join(D, 'course-square.html'), 'w', encoding='utf-8').write(SQ % ctx)
print('écrit course-product.html, course-square.html')
