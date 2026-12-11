css=open('base.css').read(); defs=open('svgdefs.html').read()
ARW='<svg width="44" height="24" viewBox="0 0 44 24"><path d="M2 12 H40 M30 3 L41 12 L30 21" stroke="currentColor" stroke-width="3" fill="none" stroke-linecap="round"/></svg>'
def btn(x,y,c='var(--k)'): return f'<div class="a btn" style="left:{x}px;top:{y}px;color:{c}">{ARW}</div>'
def page(posts): return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{css}</style></head><body>{defs}'+''.join(f'<div class="p" id="p{i+1}" {a}>{b}</div>' for i,(a,b) in enumerate(posts))+'</body></html>'
STAR='<svg width="{w}" height="{w}" viewBox="0 0 24 24"><path d="M12 0 L13 10 L19 5 L14 11 L24 12 L14 13 L19 19 L13 14 L12 24 L11 14 L5 19 L10 13 L0 12 L10 11 L5 5 L11 10 Z" fill="{c}"/></svg>'
covers=[
('', f'''<div class="a m" style="top:80px;left:80px">Conseil branding 01</div>
<div class="a T" style="top:180px;left:80px;right:60px;font-size:138px"><span style="font-size:210px">5</span> erreurs<br>qui affaiblissent<br>votre <span class="hl">identité</span><br>de marque.</div>
<div class="a" style="left:-120px;bottom:-560px;width:1400px;height:800px;border-radius:50%;background:var(--o)"></div>
{btn(880,1150,'var(--p)')}<div class="a m" style="bottom:70px;left:80px;color:var(--p);font-size:20px">@arsia_studio</div>'''),
('style="--b:var(--v);color:var(--p)"', f'''<div class="a m" style="top:80px;left:80px">Stratégie<div class="ul"></div></div>
<div class="a T" style="top:230px;left:80px;right:80px;font-size:140px;--hc:var(--o)">Votre<br>marque<br>parle-t-elle<br><span class="hl">vraiment</span><br>à la bonne<br>personne ?</div>
<div class="a" style="right:-60px;bottom:-60px;width:380px;height:380px;border-radius:0 100% 0 100%;background:var(--s)"></div><div class="a" style="right:300px;bottom:-60px;width:220px;height:220px;border-radius:100% 0 100% 0;background:var(--s)"></div>
{btn(80,1160,'var(--p)')}'''),
('style="--b:var(--v);color:var(--p)"', '''<div class="a" style="right:0;top:0;width:640px;height:1350px"><img src="../photos/parfum.png" style="object-position:40% 50%"></div>
<div class="a" style="left:0;top:0;width:470px;height:1350px;background:var(--v)"></div>
<div class="a m" style="top:200px;left:80px;font-size:32px;line-height:2.4">Matières<br>Formes<br>Lumière<br>Couleurs<br>Détails<div class="ul" style="background:var(--o)"></div></div>
<div class="a" style="bottom:80px;left:80px;font-family:Bd;font-style:italic;font-size:44px;line-height:1.2">Ce qu'on regarde<br>avant de créer.</div>'''),
('', f'''<div class="a m" style="top:80px;left:80px">Contenu</div>
<div class="a T" style="top:200px;left:80px;right:80px;font-size:150px;--hc:var(--o);z-index:3">Créer du<br>contenu<br><span class="hl" style="color:var(--k)">sans</span><br>s'éparpiller.</div>
{btn(80,900)}
<div class="a" style="right:-180px;bottom:120px;width:520px;height:520px;border-radius:50%;background:var(--o)"></div>
<div class="a" style="left:-200px;bottom:-360px;width:1000px;height:620px;border-radius:50%;background:var(--s)"></div>'''),
('style="--b:var(--k);color:var(--p)"', '''<div class="a" style="left:0;right:0;top:0;height:780px"><img src="../photos/vitrine.png" style="object-position:50% 60%"></div>
<div class="a m" style="top:60px;left:60px;background:var(--p);color:var(--k);padding:10px 22px;font-size:22px">Local · Limoges</div>
<div class="a T" style="top:840px;left:80px;right:80px;font-size:104px;--hc:var(--o)">Vitrines de fête :<br><span class="hl">3 idées</span> pour bien<br>les photographier.</div>
<div class="a m" style="bottom:70px;left:80px;font-size:20px">@arsia_studio</div><div class="a m" style="bottom:70px;right:80px;font-size:20px">Glissez →</div>'''),
('', f'''<div class="a m" style="top:80px;left:80px">Palette créative</div>
<div class="a" style="top:260px;left:80px;width:380px">
 <div style="height:190px;border-radius:190px 190px 0 0;background:var(--o);margin-bottom:30px"></div>
 <div style="height:190px;border-radius:190px 190px 0 0;background:var(--s);margin-bottom:30px"></div>
 <div style="height:190px;border-radius:190px 190px 0 0;background:var(--v);margin-bottom:30px"></div>
 <div style="height:190px;border-radius:190px 190px 0 0;background:#EAD3B4"></div></div>
<div class="a T" style="top:280px;left:520px;right:60px;font-size:84px;letter-spacing:-2px;line-height:1.05">Une palette cohérente renforce la perception de votre marque.</div>
<svg class="a" style="left:540px;top:1010px" width="380" height="80" viewBox="0 0 380 80"><path d="M10 60 C 120 20 250 30 370 10 M40 72 C 150 45 260 50 340 38" stroke="#E85A2C" stroke-width="7" fill="none" stroke-linecap="round"/></svg>'''),
]
slides=[covers[0]]
items=[("Changer de couleurs à chaque post","Votre feed ressemble à un patchwork et personne ne vous reconnaît en scrollant.","Choisissez 3 à 5 couleurs, et tenez-vous-y."),
("Mélanger quatre polices","Chaque visuel semble venir d'une marque différente.","Deux polices suffisent : une pour les titres, une pour le texte."),
("Un logo illisible en petit","Sur une photo de profil, il devient une tache.","Testez-le à 110 pixels avant de valider."),
("Copier ce qui marche chez les autres","Vous finissez par ressembler à tout le monde.","Inspirez-vous, puis revenez à votre propre histoire."),
("Oublier à qui on parle","Un message pour tout le monde ne touche personne.","Décrivez votre client idéal en une phrase.")]
bgs=[('var(--p)','var(--k)','var(--o)'),('var(--v)','var(--p)','var(--s)'),('var(--o)','var(--p)','var(--k)'),('var(--p)','var(--k)','var(--v)'),('var(--k)','var(--p)','var(--o)')]
for i,(t,d,f) in enumerate(items):
    b,c,acc=bgs[i]
    slides.append((f'style="--b:{b};color:{c}"',f'''<div class="a m" style="top:80px;left:80px;font-size:22px">5 erreurs · identité</div><div class="a m" style="top:80px;right:80px;font-size:22px">0{i+2} / 07</div>
<div class="a" style="top:170px;left:80px;font-family:Bd;font-weight:700;font-style:italic;font-size:300px;line-height:1;color:{acc}">0{i+1}</div>
<div class="a" style="top:520px;left:80px;right:80px"><div class="T" style="font-size:100px;letter-spacing:-2px">{t}</div>
<div style="margin-top:50px;margin-right:60px;font-family:Bd;font-size:44px;line-height:1.35;opacity:.9">{d}</div></div>
<div class="a m" style="bottom:110px;left:80px;right:80px;font-size:25px;line-height:1.7;border-top:2px solid currentColor;padding-top:30px">→ {f}</div>'''))
slides.append(('style="--b:var(--o);color:var(--p)"',f'''<div class="a m" style="top:80px;right:80px;font-size:22px">07 / 07</div>
<div class="a T" style="top:260px;left:80px;right:80px;font-size:140px;--hc:var(--k)">Vous vous<br>êtes <span class="hl">reconnu&nbsp;?</span></div>
<div class="a" style="top:720px;left:80px;right:80px;font-family:Bd;font-size:50px;line-height:1.35">Pas de panique, ça se corrige. Enregistrez ce post, et écrivez-nous <b>« AUDIT »</b> en DM : on vous dit par où commencer.</div>
<div class="a" style="bottom:80px;left:80px">{STAR.format(w=110,c="#E9B800")}</div><div class="a m" style="bottom:110px;right:80px;font-size:22px">@arsia_studio</div>'''))
open('covers.html','w').write(page(covers)); open('c13.html','w').write(page(slides))
