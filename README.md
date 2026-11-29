# mObywatel, który prowadzi za rękę

Koncepcja konkursowa nowego mObywatela: aplikacja, która prowadzi przez sprawy urzędowe od początku do końca. W jednym miejscu jest poradnik, dokument wypełniony danymi z rejestrów, wysyłka i pilnowanie terminów. Asystent Mobi może działać na polskim modelu językowym **Bielik**.

**Prototyp w przeglądarce:** otwórz `index.html` albo stronę projektu na GitHub Pages. Nie wymaga logowania ani instalacji.

> Osoby, adresy, numery i dane w prototypie są fikcyjne. To nie jest aplikacja administracji publicznej. Prototyp nie używa godła ani oficjalnych grafik mObywatela.

## Co przeklikać

1. **Oś czasu, dzięki której nic nie przegapisz:** wszystkie terminy na rok, także cykliczne (OC, przegląd, raty podatku, PIT, 800+, ważność dokumentów). Filtry i eksport do kalendarza telefonu.
2. **Sprawa z poradnikiem:** Pomoc → Auto → Kupno używanego auta. Krok po kroku, najczęstsze błędy i wzór umowy wypełniony danymi z mObywatela, do pobrania lub wydruku.
3. **Ustawienia przyjazne dla każdego:** pierwsze uruchomienie z wyborem tekstu, języka i zgód na dane, a w ustawieniach profile „Słabo widzę”, „Słabo słyszę”, „Trudno mi klikać”, „Wolę prościej”.

Więcej: przeprowadzka jako jedna sprawa dla czterech urzędów (z potwierdzeniem właściciela mieszkania i trybem pokazu do przesuwania czasu), „Odeszła bliska osoba” z terminem SD-Z2, pomoc bliskiej osobie (prosty ekran dla seniora), pokazanie samej pełnoletności, praca bez internetu, języki polski, angielski i ukraiński.

## Asystent na Bieliku (opcjonalnie, lokalnie)

W wersji online Mobi odpowiada według przygotowanych scenariuszy. Z prawdziwym modelem prototyp łączy się przez serwer z otwartej paczki prototypu mObywatel.ai (licencja MIT, autor Janusz Cieszyński).

1. Zainstaluj [Ollama](https://ollama.com) i pobierz model:
   `ollama pull SpeakLeash/bielik-11b-v3.1-instruct:Q4_K_M`
2. W paczce mobywatel-ai podmień `serwer/agent.py` na `bielik/agent.py` z tego repozytorium. Zmiany: tryb lekki (`LEKKI=1`, mniej narzędzi na wolniejszych komputerach) i poprawki odpowiedzi dla mniejszych modeli.
3. Skopiuj `index.html` do `mockup/` pod nazwą `mobywatel-sprawy.html`.
4. Uruchom serwer (Windows PowerShell):
   ```
   $env:PYTHONUTF8="1"; $env:PROVIDER="zgodny"; $env:LEKKI="1"
   $env:OPENAI_BASE_URL="http://127.0.0.1:11434/v1"
   $env:MODEL="SpeakLeash/bielik-11b-v3.1-instruct:Q4_K_M"
   $env:MODEL_TIMEOUT="300"
   python serwer\server.py
   ```
5. Otwórz `http://127.0.0.1:8790/mobywatel-sprawy.html`. W nagłówku asystenta pojawi się napis „Bielik, odpowiada na żywo”.

`bielik/test_bielika.py` to egzamin z 15 pytań, który sprawdza, czy model sięga po właściwe narzędzia. `bielik/uruchom-z-bielikiem.bat` uruchamia całość jednym dwuklikiem na Windowsie.

## Licencje

Kod tej koncepcji można wykorzystywać na licencji MIT. `bielik/agent.py` to zmodyfikowany plik z paczki mobywatel-ai: obowiązuje jego licencja MIT (`bielik/LICENSE-mobywatel-ai.txt`). Treści poradników w prototypie są poglądowe i przed wdrożeniem wymagają weryfikacji z kartami usług gov.pl.
