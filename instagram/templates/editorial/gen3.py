exec(open('gen.py').read().split("covers=[")[0])
bgs=[('var(--p)','var(--k)','var(--o)'),('var(--v)','var(--p)','var(--s)'),('var(--o)','var(--p)','var(--k)'),('var(--p)','var(--k)','var(--v)'),('var(--k)','var(--p)','var(--o)')]
def carousel(label,items,cta_title,cta_hl,cta_body):
    N=len(items)+2; out=[]
    for i,(t,d,f) in enumerate(items):
        b,c,acc=bgs[i%5]
        out.append((f'style="--b:{b};color:{c}"',f'''<div class="a m" style="top:80px;left:80px;font-size:22px">{label}</div><div class="a m" style="top:80px;right:80px;font-size:22px">0{i+2} / 0{N}</div>
<div class="a" style="top:170px;left:80px;font-family:Bd;font-weight:700;font-style:italic;font-size:300px;line-height:1;color:{acc}">0{i+1}</div>
<div class="a" style="top:520px;left:80px;right:80px"><div class="T" style="font-size:96px;letter-spacing:-2px">{t}</div>
<div style="margin-top:50px;margin-right:60px;font-family:Bd;font-size:44px;line-height:1.35;opacity:.9">{d}</div></div>
<div class="a m" style="bottom:110px;left:80px;right:80px;font-size:25px;line-height:1.7;border-top:2px solid currentColor;padding-top:30px">→ {f}</div>'''))
    out.append(('style="--b:var(--o);color:var(--p)"',f'''<div class="a m" style="top:80px;right:80px;font-size:22px">0{N} / 0{N}</div>
<div class="a T" style="top:240px;left:80px;right:80px;font-size:128px;--hc:var(--k)">{cta_title} <span class="hl">{cta_hl}</span></div>
<div class="a" style="top:720px;left:80px;right:80px;font-family:Bd;font-size:48px;line-height:1.35">{cta_body}</div>
<div class="a" style="bottom:80px;left:80px">{STAR.format(w=110,c="#E9B800")}</div><div class="a m" style="bottom:110px;right:80px;font-size:22px">@arsia_studio</div>'''))
    return out
C={
'2026-12-17':carousel('Stratégie · cible',[
 ("Vous parlez à tout le monde","Résultat : personne ne se sent vraiment concerné.","Choisissez une personne précise à qui vous adresser."),
 ("Vous dites ce que vous faites, pas ce que ça change","Vos clients achètent un résultat, pas une liste de services.","Parlez de leur problème avant votre solution."),
 ("Vous utilisez vos mots, pas les leurs","Le jargon met de la distance entre vous et vos clients.","Reprenez les mots exacts qu'ils emploient."),
 ("Vous êtes partout à la fois","On s'épuise, et le message se dilue.","Misez sur 1 ou 2 canaux où vos clients sont vraiment.")],
 "Pas sûr de qui est votre","client idéal&nbsp;?","Le questionnaire gratuit vous aide à le définir en 10 minutes. Le lien est dans notre bio."),
'2026-12-22':carousel('Local · vitrines de fête',[
 ("Sortez à l'heure bleue","Juste après le coucher du soleil, la vitrine éclairée ressort sur un ciel encore bleu.","En décembre, visez la fin d'après-midi, vers 17 h."),
 ("Cadrez de biais, pas de face","Vous évitez les reflets et vous gagnez de la profondeur.","Placez-vous en diagonale de la vitrine."),
 ("Ajoutez un détail vivant","Une main qui pousse la porte, un sac qui sort, une guirlande en premier plan.","Une photo vivante donne envie d'entrer.")],
 "Vous connaissez un","commerçant&nbsp;?","Partagez-lui ce post : sa vitrine mérite d'être vue, à Limoges comme sur Instagram."),
'2027-01-05':carousel('Contenu · organisation',[
 ("Fixez trois piliers","Chaque publication rentre dans une case : conseils, coulisses ou offre.","Vous ne partez plus jamais d'une page blanche."),
 ("Gardez un rythme tenable","Deux posts par semaine toute l'année valent mieux que sept pendant un mois.","Choisissez un rythme que vous tiendrez en période chargée."),
 ("Produisez en une seule fois","Photos et textes du mois, préparés en une demi-journée.","Bloquez ce créneau dans votre agenda."),
 ("Recyclez ce qui marche","Un carrousel devient un Reel, une story, un e-mail.","Une bonne idée mérite plusieurs vies.")],
 "Besoin d'y voir","plus clair&nbsp;?","Enregistrez ce post, et écrivez-nous «&nbsp;AUDIT&nbsp;» en DM : on vous dit par où commencer."),
'2027-01-09':carousel('Design · typographie',[
 ("Elle parle avant les mots","Une serif évoque l'héritage et le savoir-faire, une linéale la modernité.","Choisissez une police qui dit la même chose que vous."),
 ("Elle crée la reconnaissance","La même police partout, et on vous identifie sans voir le logo.","Utilisez-la sur tous vos supports, sans exception."),
 ("Elle guide la lecture","Titre, sous-titre, texte : la hiérarchie dit quoi lire en premier.","Jouez sur la taille et la graisse, pas sur dix polices."),
 ("Deux polices suffisent","Une pour les titres, une pour le texte.","Au-delà, l'identité se brouille.")],
 "Et votre","police&nbsp;?","Vous ressemble-t-elle ? Envoyez-nous votre logo en DM : on vous dit ce qu'il raconte de votre marque."),
}
import json
for d,sl in C.items(): open(f'car_{d}.html','w').write(page(sl)); print(d,len(sl))
