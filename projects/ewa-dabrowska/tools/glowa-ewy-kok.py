import sys; sys.argv=['x']
exec(open('gen.py').read().split('VARIANTS = [')[0])
OLD_KOK = NOW_HAIR[-2:]
BASE_HAIR = NOW_HAIR[:-2]
def head(kok):
    # kok behind ear and earring
    return BUST + NECK + kok + EARS + EARRINGS + [p(FACE_D,1.53)] + FEATURES + BASE_HAIR
def kok(outer, inner, strands=()):
    # outer runs top->bottom on the outside, inner runs bottom->top along the face
    fill = outer + " " + inner[inner.index('C'):] + " Z"
    return [fillonly(fill), p(outer,1.41), p(inner,1.41)] + [p(s,1.2) for s in strands]
V = [
 ("Teraz", "kreski koka prawie się pokrywają", head(OLD_KOK)),
 ("1", "odrobinę grubszy (+2 px)", head(kok(
   "M 67.7 30.8 C 66.9 32.4 64.4 35.2 63.6 37.8 C 62.8 40.6 62.8 43.6 63.4 45.8 C 64 47.8 65.6 49.4 66.4 50.2",
   "M 66.4 50.2 C 66.9 48.8 67.3 46.6 67.3 44.4 C 67.3 41.8 67.4 38.6 67.9 36 C 68.2 34.2 68.2 32.4 67.7 30.8"))),
 ("2", "grubszy (+3,5 px), z jednym pasmem w środku", head(kok(
   "M 67.7 30.8 C 66.4 32.6 63.2 35.4 62.2 38.2 C 61.2 41.2 61.3 44.6 62.3 47 C 63.2 48.9 65.3 49.9 66.4 50.2",
   "M 66.4 50.2 C 67.3 48.6 67.9 46.2 67.9 43.8 C 67.9 41 68.2 38 68.6 35.6 C 68.8 33.8 68.5 32.2 67.7 30.8",
   ["M 66.2 34.4 C 65 37 64.4 40.4 64.6 43.6 C 64.8 45.6 65.4 47.4 66 48.6"]))),
 ("3", "puszysty (+4,5 px), dwa pasma, nieregularny brzeg", head(kok(
   "M 67.7 30.8 C 66 32.2 62.6 34.4 61.3 37.4 C 60.2 39.8 60.8 41.6 60.3 43.6 C 59.9 45.6 61 47.6 62.6 48.6 C 64 49.6 65.4 49.9 66.4 50.2",
   "M 66.4 50.2 C 67.4 48.6 68 46.2 68 43.8 C 68 41 68.3 38 68.7 35.6 C 68.9 33.8 68.6 32.2 67.7 30.8",
   ["M 66 34 C 64.4 36.6 63.4 39.8 63.4 43 C 63.4 45 64 46.8 64.8 48.2",
    "M 67.2 37.8 C 66.4 40.4 66.2 43.4 66.6 46.4"]))),
]
def svg(els, vb, w, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">' + "".join(els) + "</svg>"
cards=[]
for k,l,els in V:
    big = svg(els, "52 -2 50 56", 300, 336)
    small = svg(els, "0 -10 165.4 110", 165, 110)
    cards.append(f'<div class="card"><div class="k">{k}</div><div class="l">{l}</div><div class="big">{big}</div><div class="cap">zbliżenie ×6</div><div class="small">{small}</div><div class="cap">skala jak na stronie (1:1)</div></div>')
html=open('sheet.html').read()
head_html=html.split('<div class="wrap">')[0]
html=head_html.replace('width:270px','width:310px')+'<div class="wrap"><h1>Głowa Ewy - grubszy, puszystszy kok (mała poprawka)</h1><div class="sub">Reszta głowy bez zmian. Kok wychodzi spod lewego ucha, w środku ma białe wypełnienie, ucho i kolczyk są przed nim. Nic nie zmienione we Framerze.</div><div class="row">'+''.join(cards)+'</div></div></body></html>'
open('sheet2.html','w').write(html)
