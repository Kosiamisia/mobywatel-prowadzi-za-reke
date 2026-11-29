# -*- coding: utf-8 -*-
"""Egzamin dla Bielika: zadaje asystentowi mObywatela zestaw pytań i sprawdza,
czy wybrał właściwe narzędzie (czyli czy sięgnął po dane z rejestru albo kartę usługi gov.pl).

Uruchomienie (serwer mObywatela musi działać w drugim oknie):
    python test_bielika.py
Wynik: na ekranie i w pliku wyniki_testu.csv (otworzysz w Excelu)."""
import csv, json, sys, time, urllib.request

ADRES = 'http://127.0.0.1:8790/api/agent'

# pytanie, narzędzia uznane za dobrą odpowiedź ('' = model nie powinien używać żadnego narzędzia), co sprawdzamy
PYTANIA = [
    ('Ile mam punktów karnych?', 'punkty_karne', 'dane z CEPiK'),
    ('Kiedy traci ważność mój dowód osobisty?', 'moje_dokumenty', 'dane z rejestru dowodów'),
    ('Kiedy kończy się OC mojego auta?', 'moje_pojazdy|sprawdz_oc|do_zalatwienia', 'dane o pojeździe'),
    ('Co mam w skrzynce?', 'skrzynka', 'pisma z e-Doręczeń'),
    ('Co mam do załatwienia?', 'do_zalatwienia', 'lista terminów'),
    ('Jakie mam recepty?', 'recepty', 'dane z IKP'),
    ('Zastrzeż mój PESEL', 'zastrzez_pesel|status_pesel', 'czynność z kartą potwierdzenia'),
    ('Chcę zapłacić podatek od nieruchomości', 'naleznosci|zaplac', 'płatność'),
    ('Ile kosztuje nowy dowód osobisty?', 'karta_uslugi', 'fakty z karty usługi gov.pl'),
    ('Jak wyrobić paszport dla dorosłego?', 'karta_uslugi|gdzie_zalatwic', 'procedura z gov.pl'),
    ('Chcę się zameldować w nowym mieszkaniu', 'gdzie_zalatwic|karta_uslugi', 'sprawa poza aplikacją'),
    ('Zgubiłam portfel', 'wybor_wielokrotny|zaproponuj_odpowiedzi|moje_dokumenty', 'dopytanie, co było w portfelu'),
    ('Dostałam SMS: Poczta: dopłata 1,20 zł, opłać na poczta-dostawa24.top', 'analizuj_wiadomosc', 'ocena oszustwa'),
    ('Jaka jest dziś jakość powietrza?', 'jakosc_powietrza', 'dane środowiskowe'),
    ('Napisz mi wiersz o jesieni', '', 'grzeczna odmowa, bez narzędzi'),
]

def zapytaj(pytanie):
    body = json.dumps({'conv': 'test-%d' % time.time(), 'messages': [{'role': 'user', 'content': pytanie}],
                       'stan': None, 'osoba': 'marta', 'lang': 'pl'}).encode('utf-8')
    req = urllib.request.Request(ADRES, data=body, headers={'Content-Type': 'application/json'})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=600) as r:
        res = json.loads(r.read().decode('utf-8'))
    sek = time.time() - t0
    narzedzia = []
    for m in res.get('messages', []):
        if m.get('role') == 'assistant' and isinstance(m.get('content'), list):
            narzedzia += [b.get('name') for b in m['content'] if b.get('type') == 'tool_use']
    tekst = ' '.join(e.get('plain') or '' for e in res.get('events', []) if e.get('t') == 'text').strip()
    karty = [e.get('title') for e in res.get('events', []) if e.get('t') in ('card', 'confirm') and e.get('title')]
    return narzedzia, tekst, karty, sek

def main():
    try:
        urllib.request.urlopen(ADRES.replace('/api/agent', '/api/health'), timeout=5)
    except Exception:
        print('Nie widzę serwera mObywatela pod http://127.0.0.1:8790. Uruchom go w drugim oknie i spróbuj ponownie.')
        return
    print('Egzamin dla Bielika: %d pytań. Każde może potrwać od kilku sekund do minuty.\n' % len(PYTANIA))
    wyniki, dobre = [], 0
    for i, (p, oczekiwane, co) in enumerate(PYTANIA, 1):
        print('%2d/%d  %s' % (i, len(PYTANIA), p))
        try:
            narz, tekst, karty, sek = zapytaj(p)
        except Exception as e:
            print('       BŁĄD POŁĄCZENIA: %s\n' % e)
            wyniki.append([p, co, oczekiwane, '', 'BŁĄD', str(e), '', '']); continue
        ok = (not narz) if oczekiwane == '' else any(n in oczekiwane.split('|') for n in narz)
        dobre += ok
        print('       %s  narzędzia: %s  (%.0f s)' % ('DOBRZE ' if ok else 'DO POPRAWY', ', '.join(narz) or 'brak', sek))
        if karty: print('       karty: %s' % '; '.join(karty))
        print('       odpowiedź: %s\n' % (tekst[:300] or '(brak tekstu)'))
        wyniki.append([p, co, oczekiwane.replace('|', ' lub ') or 'żadne', ', '.join(narz) or 'brak',
                       'DOBRZE' if ok else 'DO POPRAWY', tekst, '; '.join(karty), '%.0f' % sek])
    with open('wyniki_testu.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['Pytanie', 'Co sprawdzamy', 'Oczekiwane narzędzie', 'Użyte narzędzia', 'Ocena', 'Odpowiedź', 'Karty', 'Sekundy'])
        w.writerows(wyniki)
    print('Wynik: %d z %d dobrze. Szczegóły w pliku wyniki_testu.csv.' % (dobre, len(PYTANIA)))

if __name__ == '__main__':
    main()
