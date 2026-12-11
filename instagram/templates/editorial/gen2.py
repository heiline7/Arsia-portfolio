exec(open('gen.py').read().split("slides=[covers[0]]")[0])
extra=[
('', f'''<div class="a m" style="top:80px;left:80px">Design</div>
<div class="a" style="right:-160px;bottom:-140px;width:620px;height:620px;border-radius:50%;background:var(--o)"></div>
<div class="a" style="right:40px;bottom:-330px;font-family:Bd;font-weight:700;font-size:1050px;line-height:1;color:var(--v)">a</div>
<div class="a T" style="top:190px;left:80px;right:80px;font-size:128px;z-index:3">Pourquoi<br>la <span class="hl">typographie</span><br>change tout<br>dans une<br>identité ?</div>'''),
('style="--b:var(--v);color:var(--p)"', f'''<div class="a m" style="top:80px;left:80px">Le studio · 2027</div>
<div class="a" style="left:50%;margin-left:-380px;top:860px;width:760px;height:760px;border-radius:50%;background:var(--o)"></div>
<div class="a" style="left:50%;margin-left:-200px;top:1140px;width:400px;height:520px;border-radius:200px 200px 0 0;background:var(--s)"></div>
<div class="a T" style="top:200px;left:80px;right:80px;font-size:122px;--hc:var(--o)">Lancez 2027<br>avec une image<br>qui vous <span class="hl">ressemble.</span></div>
<div class="a m" style="top:740px;left:80px;font-size:24px;z-index:3">Questionnaire gratuit · lien en bio</div>'''),
]
open('covers2.html','w').write(page(extra))
