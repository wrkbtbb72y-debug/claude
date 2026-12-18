# About - inspiracje i warianty (2026-12-16)

Przegląd stron About artystów (land art, rzeźba) i studiów designu, zebrany do projektu podstrony About.
Linki prowadzą bezpośrednio na podstronę About / Biography (sprawdzone 2026-12-16).

## Typy układów

**1. Krótki biogram + długie listy CV na jednej stronie**
- Faye Toogood - https://fayetoogood.com/about - krótkie intro, portret, potem listy: wystawy, nagrody, monografie, kontakt.
- Sabine Marcelis - https://sabinemarcelis.com/about - dwa akapity, potem kontakt, zespół, galerie, kolekcje muzeów, tabela nagród.
- Formafantasma - https://formafantasma.com/studio - intro studia, profil w 3 akapitach, listy klientów, nagród, współpracowników, adresy.
- Nils-Udo - https://www.nils-udo.com/biography-2/?lang=en - sam nagłówek „Biography” i chronologiczne listy wystaw i publikacji, bez zdjęcia.
- Chris Drury (podstrona Biography) - https://chrisdrury.co.uk/about/biography/ - krótkie intro z datami, potem listy rok po roku.

**2. Opowieść / esej (długa proza, mało grafiki)**
- Olafur Eliasson - https://olafureliasson.net/biography/ - ok. 10 akapitów chronologicznie, CV jako PDF.
- Magdalena Abakanowicz - https://abakanowicz.art.pl/en/biografia-en.php - długa narracja, osobne podstrony: wystawy, kolekcje, nagrody.
- Thomas Dambo - https://www.thomasdambo.com/about - nagłówek-hasło „Waste No More”, 5 akapitów, zdjęcie artysty dopiero na końcu.

**3. Strona-magazyn: zdjęcia + kilka sekcji**
- Martin Hill - https://martinhill.squarespace.com/about - sekcje (współpraca, praktyka, wystawy, biografia) przeplatane zdjęciami i portretami.
- Studio Tomás Saraceno - https://studiotomassaraceno.org/about/ - zdjęcie pod nagłówkiem, bio, projekty, zespół, galerie, kontakt.
- Wolfgang Buttress - https://www.wolfgangbuttress.com/studio - jednozdaniowe bio, zdjęcia pracowni, zespół, oś czasu projektów, nagrody.

**4. Krótkie intro + odsyłacze do podstron**
- Chris Drury - https://chrisdrury.co.uk/about/ - dwa akapity, linki do Biography i Bibliography, zdjęcie.

## Warianty w Figmie

Plik „E.D. Web”, strona **About** `822:2` (Desktop 1200). Wspólne: nawigacja, wyśrodkowany nagłówek jak na `/projects`
(etykieta ABOUT + zdanie Body 3 48 px), zdjęcie Ewy z sekcji About na Home, stopka jako szara zaślepka.
- **A - klasyczny** `823:4` (typ 1): szerokie zdjęcie, cytat obok biogramu, Practice 01-04, CV w wierszach z kreskami.
- **B - esej** `824:4` (typ 2): mniejsze zdjęcie na środku, wąska kolumna tekstu 640 px, duży cytat, CV w 3 kolumnach, lista wystaw.
- **C - podział + fakty** `825:4` (typ 1 + 3): pionowy kadr portretu (sticky), tabela faktów, biogram, nagrody; ciemny pas z cytatem.
- **D - tekst + zdjęcie** `906:138` (2026-12-18, na bazie C): po lewej sam tekst opisowy, po prawej zdjęcie na początku kolumny, pod nim fakty i nagrody. Jako jedyny ma prawdziwą nawigację (`906:139`) i stopkę (`906:222`) odwzorowane z ED Official (szablon Navi-Footer, Desktop).

Teksty: robocze, z portfolio (`content/bio.md`, `content/awards-press.md`), po angielsku; nagłówki-hasła wymyślone na próbę.
Autor zdjęcia: TODO.
