"""Graficzna mapa: co zostało do zrobienia na stronie Ewy.
Dane zmieniaj w AREAS / STAGES / KURS, potem: python3 build.py WYJSCIE.html
Poziom w naczyniu = gotowe / (gotowe + do 31 grudnia), liczone punktami."""
import re, sys, html
from pathlib import Path
IK = Path(__file__).resolve().parents[2] / 'content' / 'ikony'
STAN = '30 grudnia 2026'
F = 'https://framer.com/projects/ED-Official--1pgu05VffCG4txkvvbcD?node='
P, C, E = 'p', 'c', 'e'
WHO = {P: 'Ty', C: 'Claude', E: 'Ewa'}

# (nazwa, rysunek, gotowe, do 31.12 [(tekst, kto)], później)
AREAS = [
 ('Home', 'nowy-gatunek',
  ['Pierwszy ekran z przyciskiem Explore Works', 'Rozsypane zdjęcia prac ruszające się przy scrollu',
   'Cytat, który się zatrzymuje obok zdjęcia', 'Układ na komputer, tablet i telefon', 'Rysunki przy wierszach Practice', 'Ruch rysunków w Practice', 'Cytat bez animacji słów, zatrzymuje się i nic więcej', '„Read more” prowadzi do About'],
  [('Practice: rysunek do Land Art i ruch śpiewaczek', P), ('Tablet: zdjęcie na górze zasłania „&”, czy tak ma być', P),
   ('Przegląd „latających kafelków” i uwag mentorki', C)],
  ['Oznaczenia sekcji: przywrócić czy usunąć', 'Logotypy instytucji']),
 ('Work', 'herd',
  ['Widok Grid i widok List', 'Zdjęcie i rysunek po najechaniu na wiersz listy', 'Sekcja Locations z mapami i pineskami, także na telefonie',
   'Rysunki i linia ziemi w intro', 'Jednolite nazwy i numery prac', 'Filmy w trzech kafelkach', 'Osobny układ na duży i mały telefon'],
  [('Ocenić rysunek Pełzaczy i ruch postaci w intro', P), ('Rok pracy Kłos', E)],
  ['Hover kafelków w widoku Grid', 'Dymek obok kursora']),
 ('Strona pracy', 'sloneczny-stwor',
  ['Układ na komputer, tablet i telefon', 'Układ z roboczej 4 podpięty do wszystkich prac w CMS', 'Zakładki Partners, Specifications, Press i Location',
   'Location przy 4 pracach z mapy na Work', 'Rysunek przy cytacie w każdej pracy', 'Artykuły przy 15 pracach', 'Galeria przewijana w bok i ruch w zdjęciach',
   'Zdjęcia mają opisy alt', 'Puste miejsca same się ukrywają', 'Previous i Next przez wszystkie prace', 'Animacje sprawdzone w Preview', 'Zdjęcia wybrane z Dysku Ewy', 'Filmy na stronach Herd i Whirling', 'Szkice 20 angielskich opisów'],
  [('Obejrzeć strony prac w Preview i na telefonie', P), ('Przejrzeć 20 angielskich opisów', P),
   ('Krótkie teksty w 3 pracach, w których ich brakuje', C),
   ('Większe zdjęcia do części prac', E), ('Zgoda na opisy i brakujące: Kłos, Rzeźby kameralne', E), ('Partnerzy i status prac', E)],
  ['Szerokie zdjęcia: osobny kadr albo zdjęcie na telefon', 'Autorzy zdjęć', 'Więcej filmów', 'Znaczek kategorii', 'Zdjęcie po najechaniu na Previous i Next', 'Płynne przejście do kolejnej pracy']),
 ('About', 'karmiaca',
  ['Intro z rysunkami', 'Tekst, którego słowa ciemnieją po kolei', 'Nowy układ na trzech ekranach', 'Materials, Media, Biography i Recognition zamiast listy podpunktów', 'Zakończenie strony z Tańcem deszczu', 'Telefon: wyrównanie dużego tekstu', 'Ewa porusza głową, Kłos oddycha'],
  [('Ocenić nową stronę w Preview', P), ('Zdecydować, czy wraca tekst Themes', P),
   ('Przegląd według zasad kursu', C), ('Zgoda na bio, nagrody i autorzy zdjęć', E)],
  ['Sekcja Publications (termin otwarty)', 'Nowe miejsce dla świni z prosiętami']),
 ('Stopka', 'owl-spirit',
  ['Układ na komputer, tablet i telefon', 'Kopiowanie maila z potwierdzeniem', 'Jedna stopka dla wszystkich stron', 'Nowy ruch przy wjeżdżaniu, na wszystkich stronach'],
  [('„Site credits” i Privacy Policy: czy zostają', P), ('Prawdziwy e-mail', E), ('Linki do Instagrama i Facebooka', E)],
  []),
 ('Nawigacja', 'animal',
  ['Trzy pozycje: Work, About, Contact', 'Pasek chowa się przy scrollu w dół i wraca w górę', 'Pasek dopasowany do jasnych i ciemnych sekcji', 'Podkreślenie po najechaniu i na bieżącej stronie'],
  [('Ocenić nowe logo Ewy Dąbrowskiej w pasku', P), ('Najwęższe telefony (320 px): „Contact” jest ucięte', C)],
  ['Układ linków: po prawej, panel czy „talerzyk” na dole', 'Ekran menu na telefonie']),
 ('Przyciski', 'wirowanie',
  ['Folder „Buttony” w Assets', 'Strona robocza ze wszystkimi przyciskami i linkami', 'Hover mają Explore Works, Go Back i kopiowanie maila', 'Jedna rysowana strzałka i hover w menu, Read more, View selected works i Back to Top', 'Previous i Next: klikalna cała ramka'],
  [('Zatwierdzić wspólny wygląd', P),
   ('Osobny styl tekstowy przycisków zamiast kilku różnych', C), ('Hover na pozostałych przyciskach', C),
   ('Komplet stanów: default, hover, focus, pressed', C)],
  ['Zamienić luźne linki w komponenty']),
 ('Cała strona', 'rekonstrukcja-drzewa',
  ['10 stylów tekstu', 'Animacje wymagane w kursie', 'Opisy zdjęć i linków', 'Favicon (głowa Słonecznego Stwora)', 'Strona opublikowana pod adresem roboczym', 'Plan Basic i publikacja 29 grudnia', 'Przejścia między stronami'],
  [('Zgoda na kolejną publikację: zmiany z 30 grudnia nie są na żywo', P), ('Sprawdzić stronę na iPhonie', P), ('Własna domena', P),
   ('Obrazek do udostępniania', C), ('Tytuły i opisy podstron', C), ('Struktura i nazwy warstw według kursu', C),
   ('Usunąć strony testowe i robocze', C), ('Test od 1920 do 390 px', C)],
  ['Język polski (na sam koniec)', 'Strona 404', 'Własny kursor',
   'Decyzja: kiedy przebudować rysunki na dwie wspólne grubości linii i jeden kolor', 'Analityka i dane dla wyszukiwarek']),
]
STAGES = [('Budowa stron', 'Home, Work, strona pracy i About stoją', 'done'),
 ('Dopracowanie wyglądu', 'Tu jesteś. Zostały głównie Twoje oceny i przyciski', 'here'),
 ('Treści od Ewy', 'Zdjęcia, opisy, e-mail, linki, bio', ''),
 ('Porządki pod kurs', 'Obrazek do udostępniania, tytuły, warstwy, przyciski', ''),
 ('Test i wysłanie', 'Test na ekranach, domena, zaliczenie', '')]
TERAZ = [
 ('1. Ty: obejrzyj i daj zgodę', 'Obejrzyj w Preview nową About, logo w pasku i ruch w intro na Work. Potem zdecyduj o publikacji, bo zmian z 30 grudnia nie ma jeszcze na żywo.', []),
 ('2. Ewa: pięć odpowiedzi', 'Prawdziwy e-mail, linki do Instagrama i Facebooka, zgoda na bio i opisy prac, rok Kłosa. Większe zdjęcia mogą dojść po terminie.', []),
 ('3. Claude: porządki pod kurs', 'Obrazek do udostępniania, tytuły i opisy podstron, struktura i nazwy warstw, hover na pozostałych przyciskach.', []),
 ('4. Na koniec: test', 'Claude sprawdza szerokości od 1920 do 390 px, a Ty otwierasz stronę na iPhonie. Potem można wysyłać na zaliczenie.', []),
]
# 21 warunków: 2 = spełniony, 1 = częściowo, 0 = brak
KURS = {3: 'Teksty: opisy prac i bio czekają na zgodę', 5: 'Header, main, section i footer na każdej stronie', 6: 'Wrappery z maksymalną szerokością',
 7: 'Test od 1920 do 390 px', 10: 'Wszystkie kolory ze stylów', 11: 'Stopka jako komponent', 12: 'Hover na pozostałych przyciskach',
 16: 'Tytuły i opisy podstron', 17: 'Obrazek do udostępniania (favicon gotowy)', 18: 'Nazwy wszystkich warstw', 19: 'Znaczniki elementów'}
KZERO = {7}

e = html.escape
def icon(n):
    s = (IK / f'{n}.svg').read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    w, h = map(float, vb.split()[2:])
    body = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1).replace('#1f1f1f', 'currentColor')
    return f'<svg class="ik" viewBox="{vb}" style="--r:{w/h:.3f}" aria-hidden="true">{body}</svg>'
def leaf(v):
    d = 'M12 46C3 34 3 16 12 3 21 16 21 34 12 46Z'
    fill = {2: f'<path class="f" d="{d}"/>', 1: '<path class="f" d="M12 46C5 37 3.5 30 4.4 23H19.600C20.500 30 19 37 12 46Z"/>', 0: ''}[v]
    return f'<svg class="leaf" viewBox="0 0 24 60" aria-hidden="true">{fill}<path d="{d}M12 14V58"/></svg>'
def items(xs):
    return ''.join(f'<li>{e(x)}</li>' if isinstance(x, str) else f'<li>{e(x[0])} <span class="who {x[1]}">{WHO[x[1]]}</span></li>' for x in xs)

D = sum(len(a[2]) for a in AREAS); N = sum(len(a[3]) for a in AREAS)
ves = pan = ''
for i, (n, ic, done, now, later) in enumerate(AREAS):
    p = round(100 * len(done) / (len(done) + len(now)))
    sel = n == 'Strona pracy'
    ves += (f'<button class="v" id="v{i}" aria-expanded="{str(sel).lower()}" aria-controls="p{i}" style="--p:{p}">'
            f'<span class="t"><span class="w"></span>{icon(ic)}</span><span class="n">{n}</span>'
            f'<span class="k">{len(done)} z {len(done)+len(now)}</span></button>')
    lat = f'<div><h4>Może poczekać</h4><ul class="z">{items(later)}</ul></div>' if later else ''
    pan += (f'<section class="p" id="p{i}" aria-labelledby="v{i}"{"" if sel else " hidden"}><h3>{n}</h3><div class="c3">'
            f'<div><h4>Do 31 grudnia</h4><ul>{items(now)}</ul></div><div><h4>Gotowe</h4><ul class="g">{items(done)}</ul></div>{lat}</div></section>')
def by(w): return ''.join(f'<li>{e(t)} <small>{a[0]}</small></li>' for a in AREAS for t, k in a[3] if k == w)
def cnt(w): return sum(k == w for a in AREAS for _, k in a[3])
def odm(n):
    return 'punkt' if n == 1 else 'punkty' if n % 10 in (2,3,4) and n % 100 not in (12,13,14) else 'punktów'
st = ''.join(f'<li class="{c}">{icon("singers-from-cered") if c=="here" else ""}<b>{t}</b><span>{d}</span></li>' for t, d, c in STAGES)
ter = ''.join(f'<li><h3>{t}</h3><p>{d}</p>' + (f'<p class="l">{"".join(f"<a href={chr(34)}{u}{chr(34)}>{x}</a>" for x,u in ls)}</p>' if ls else '') + '</li>' for t, d, ls in TERAZ)
val = lambda i: 0 if i in KZERO else 1 if i in KURS else 2
lv = ''.join(leaf(v) for v in sorted((val(i) for i in range(1, 22)), reverse=True))
kl = ''.join(f'<li>{leaf(val(i))}<span>{t}</span></li>' for i, t in sorted(KURS.items(), key=lambda x: -val(x[0])))
ok = 21 - len(KURS)

out = (Path(__file__).parent / 'szablon.html').read_text()
for k, v in dict(STAN=STAN, D=D, N=N, ALL=D+N, STAGES=st, VES=ves, PAN=pan, TERAZ=ter, PL=by(P), CL=by(C), EL=by(E),
                 PN=f'{cnt(P)} {odm(cnt(P))}', CN=f'{cnt(C)} {odm(cnt(C))}', EN=f'{cnt(E)} {odm(cnt(E))}', NO=odm(N), PC=cnt(P), CC=cnt(C), EC=cnt(E),
                 LEAVES=lv, KL=kl, OK=ok, HALF=21-ok-len(KZERO), ZERO=len(KZERO)).items():
    out = out.replace('{{%s}}' % k, str(v))
assert '{{' not in out
Path(sys.argv[1]).write_text(out)
print(D, N, cnt(P), cnt(C), cnt(E))
