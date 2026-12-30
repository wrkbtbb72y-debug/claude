# Animacje wyśrodkowanego tekstu - przykłady (2026-12-24)

Kontekst: Piotr szuka animacji (on appear albo przy scrollu) dla krótkiego zdania na środku ekranu między dwoma zdjęciami, strona Sun Creature (robocza 3) w ED Official.
Przykłady obejrzane w przeglądarce 24.12, chyba że zaznaczono inaczej. **Nic jeszcze nie wybrane ani wdrożone** - czeka na decyzję Piotra.

| Przykład | Ruch | Tekst na środku? | Natywnie we Framerze |
|---|---|---|---|
| [Osmo, Masked Text Reveal](https://codepen.io/osmosupply/full/pvvKezw) | po wejściu w ekran tekst wsuwa się od dołu zza niewidocznej krawędzi; przyciski Lines / Words / Letters (ruch opisany wg [strony Osmo](https://www.osmo.supply/resource/masked-text-reveal), w podglądzie widać stan końcowy) | tak | podobnie: Text Effect na linie (przezroczystość + przesunięcie), bez maski |
| [Petralithe, Notre histoire](https://www.petralithe.com/notre-histoire) | wielkie nagłówki: litery wyłaniają się pojedynczo przy scrollu; cytat o naturze na pustym tle stoi bez widocznego ruchu | tak | w czasie: Text Effect na litery; bez powiązania ze scrollem |
| [Motion, Scroll word reveal](https://examples.motion.dev/react/text-scroll-word-reveal) | tekst przypięty, słowa wyostrzają się z rozmycia wraz ze scrollem | w pionie tak, wyrównany do lewej | w czasie: Text Effect na słowa z blur; ze scrollem tylko metodą z About |
| [Codrops, Blur Reveal](https://tympanus.net/Development/ScrollBlurTypography/) | litery wyostrzają się z rozmycia wraz ze scrollem | nie | jak wyżej |
| [Webflow, Muted Text Reveal](https://muted-text-reveal-on-scroll.webflow.io) | jasnoszary tekst wypełnia się czernią wraz ze scrollem | nie | metoda z About (komponent na każde słowo) |
| [Codrops, On-Scroll Typography](https://tympanus.net/Development/OnScrollTypographyAnimations/) | wyśrodkowane tytuły z mocnym ruchem liter (obrót, skala; wg [artykułu](https://tympanus.net/codrops/2023/01/18/on-scroll-typography-animations), samego ruchu nie obejrzano) | tak | nie |

Rekomendacja: (1) linia po linii, (2) wyostrzanie słów z rozmycia, (3) ciemnienie słów jak na About.
Text Effect we Framerze działa w czasie po wejściu w ekran, nie jest powiązany z postępem scrolla (zob. decisions.md, 2026-12-19).
