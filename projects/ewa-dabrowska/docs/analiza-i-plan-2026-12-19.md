# Analiza strony ED Official i plan na dziś / jutro (2026-12-19)

Tylko odczyt: nic nie zmienione we Framerze. Źródła: ED Official (Home, Projects, About, szablon „Navi-Footer”, Desktop / Tablet / Phone), `backlog.md`, `decisions.md`, `zaliczenie-klika.md`.

## 1. Najważniejsze wnioski

1. **Do zaliczenia KLIKA brakuje głównie „papierkowych” rzeczy**, nie projektowania: favicon + Social Image (nie ma ich wcale), linki i aria-label w stopce i menu, znacznik `main` na Home, test 1920 → 390.
2. **About wygląda na skończone w 2/3.** Intro i sekcja 2 są dopracowane; pod „Materials” jest ok. 700 px pustki (Section 3 ukryta, ale strona się tam nie kończy w ładny sposób). Brakuje domknięcia przed stopką.
3. **Dużo „próbnych” rzeczy czeka na decyzję** (szklane pigułki, ikonki, wariant drzew, trawa, hover Grid). Każda otwarta próba to ryzyko, że coś zostanie przez przypadek. Warto je zamknąć jedną sesją w Preview.
4. **`zaliczenie-klika.md` jest nieaktualne:** wszystkie 3 strony mają już szablon „Navi-Footer” z top-barem i stopką (punkt #11 można prawie odhaczyć), a About jest podstroną zalinkowaną z menu (punkt #4).

## 2. Niedokończone (wg strony i backlogu)

| Gdzie | Co | Uwagi |
|---|---|---|
| Cała strona | Favicon i Social Image | KLIKA #17, brak w ustawieniach strony |
| Cała strona | Linki: Instagram / Facebook, Privacy Policy, Contact, e-mail | KLIKA #21; prawdziwy e-mail i profile od artystki = TODO |
| Home | `Main` bez znacznika `main` (Projects i About go mają) | KLIKA #19, zmiana 1 pola, bez ruszania układu |
| Home | „Explore Works” w hero: wybrany C + kolor z D, runda 2 - czy wdrożone i czy ma link? | Na Tablecie słowo „& Sculpture” wchodzi na rzeźbę, „Explore Works” ledwo widać |
| Home | Szklane pigułki (D2) „na próbę” | Zostawić / cofnąć - decyzja w Preview |
| About | Pusta przestrzeń pod „Materials”, Section 3 ukryta | Zaprojektować zakończenie albo skrócić stronę do stopki |
| About | Postać Ewy: włosy wyglądają jak czapka | Propozycje A-E gotowe (punkt 5) |
| About | Wariant drzew, trawa, ikonki Media / Themes / Materials | Do akceptacji (ikonki to moja propozycja) |
| About | Tekst bio, autor zdjęcia | Od artystki - TODO |
| Projects | Hover kafelków Grid (usunięty 2026-12-17) | Decyzja, który z `hover-inspiracje.md` |
| Projects | Locations na Phone: kafelki 502 px nachodzą na tekst, brak układu mobilnego | Research wzorców A/B/C już jest w backlogu |
| Projects | Kłos bez roku (samotna kropka „·”) | Dane od artystki albo ukryć kropkę |
| CMS | Opisy prac do akceptacji artystki, braki zdjęć w Gallery | Bez zmian od 2026-12-09 |

## 3. Niespójności zauważone na screenshotach

- **Wyrównanie leadu na Phone (About):** lead sekcji 2 jest wyśrodkowany, a wszystko pod nim (kategorie, opisy) do lewej. Na Desktop / Tablet lead jest do lewej. Propozycja: lead do lewej także na Phone (albo świadomie zostawić - wtedy wyśrodkować też intro tekstu, które już jest na środku).
- **Typografia sekcji 2 About bez presetów** (lead 46/36/28, tytuły 44/34/28, opisy 16/24) - już zapisane do „porządków typografii”, ale KLIKA #9 wymaga presetów na wszystkich tekstach. Najprościej: 3 nowe presety z dokładnie tymi wartościami (wygląd się nie zmieni).
- **Kolory w kafelkach Locations:** rgba(27,27,27,0.6) i token Night zamiast Text Grey / Text Black (zasada projektu). Wizualnie prawie to samo.
- **Odstępy w pionie na About Desktop:** między intro a sekcją 2 jest 24 px, między zdjęciem a pierwszą kreską ok. 80 px, między wierszami 56/80 px - spójne wewnątrz sekcji, ale koniec strony nie ma żadnego oddechu przed stopką (pusta biel).
- **Home Tablet (810-1439):** nagłówek hero częściowo na rzeźbie, „Explore Works” znika za nią. To ten sam problem, który runda 2 miała rozwiązać na 1200 px - sprawdzić w Preview przy 1024 i 1200.
- **Szablon ma 4 breakpointy** (Desktop, Tablet, Tablet landscape, Phone S), a strony 3. Działa, ale przy zmianach w stopce trzeba pamiętać o „Tablet landscape”.

## 4. Do sprawdzenia w Preview (jedna sesja, ok. 30-40 min)

Wymaga zalogowania Piotra do Framera w przeglądarce w aplikacji Claude.

1. Home: szklane pigułki przy scrollu w górę (blur, zanikanie białego tła Explore bar), Desktop / Tablet / Phone.
2. Home: „Explore Works” - pojawianie strzałki, hover, link.
3. Home i Projects: pasek nawigacji przy stopce (wysuwa się ciemny top-bar, Footer Bar ukryty).
4. About: sticky tekstu w sekcji 2, pojawianie wierszy Media / Themes / Materials, ile zdjęcia i tekstu widać po załadowaniu (okno 800 i 900 px).
5. About: koniec strony - jak wygląda przejście do stopki przy pustej Section 3.
6. Projects: Locations na Tablet i Phone, moment zmiany mapy.
7. „Back to top” z Lenisem (płynne przewinięcie).

## 5. Głowa Ewy - propozycje fryzury

Plik: `ewa-dabrowska/glowa-ewy-wlosy/propozycje-fryzury.png` (+ osobne SVG każdego wariantu). Zbliżenie ×4 i podgląd w skali strony.

Co jest nie tak teraz: pozioma linia nad czołem (`b_r4RAq8Y`) wygląda jak brzeg czapki, linie od czubka głowy jak szwy, a dwa krótkie kosmyki przy skroniach i jeden pasmo tylko po lewej nie pasują do reszty.

- **A** - kok na czubku, gładko zaczesane z przedziałkiem. Najczytelniejsze w małej skali.
- **B** - bob do żuchwy z grzywką na bok. Zakrywa uszy (bez kolczyków).
- **C** - długie, rozpuszczone, przedziałek pośrodku, opadają na kurtkę.
- **D** - warkocz przez lewe ramię (rozwija obecne pasmo po lewej).
- **E** - odwrotnie: wyraźna czapka z ściągaczem, jak na zdjęciu Ewy w lesie, i włosy spod niej.

Moja rekomendacja: **A** (najprostsza, czytelna przy 1:1, nie zmienia sylwetki ani wypełnienia) albo **E**, jeśli Ewa ma się kojarzyć ze zdjęciem. Wdrożenie we Framerze: podmiana ok. 10 ścieżek głowy w komponencie `s6HLGVkdg` (Ewa `cjO5Z2q8J`); w C i D trzeba też poszerzyć wypełnienie sylwetki `WFQukdqi0`, bo włosy zasłaniają kurtkę.

## 6. Plan (priorytety)

**Dziś (jeśli wrócisz):**
1. Wybór fryzury (A-E) i wdrożenie w komponencie - ok. 20 min.
2. Sesja w Preview (lista z punktu 4) i decyzje: pigułki D2, ikonki, trawa, wariant drzew - zamknąć próby.
3. About Phone: lead do lewej (1 zmiana).

**Jutro:**
1. KLIKA „szybkie punkty”: favicon + Social Image (potrzebny wybór zdjęcia i znaku - mogę przygotować 3 propozycje), `main` na Home, aria-label na ikonach social i „Back to top”, presety dla tekstów sekcji 2 About.
2. Koniec strony About: zaprojektować krótkie domknięcie (np. jeden cytat Ewy albo link „See the projects →”) zamiast pustej Section 3 - 2-3 warianty jako obrazki.
3. Aktualizacja `zaliczenie-klika.md` po sprawdzeniu każdego punktu we Framerze (#5, #6, #9, #12, #18, #19).
4. Potem: hover kafelków Grid na Projects i układ mobilny Locations.

**Czeka na artystkę:** prawdziwy e-mail, Instagram / Facebook, tekst bio i autor zdjęcia, rok Kłosa, akceptacja opisów prac.
