# Historia zmian

## 1.7.0 — 2026-12-08

### Nowe funkcje
- Import z XTB i z giełdy kryptowalut otworzysz też w Transakcjach, przyciskiem „Importuj”, a pliki wskażesz w oknie Windows („Wybierz folder” albo „Wybierz plik”) zamiast wpisywać ścieżkę. Import z XTB znajdzie też zestawienia w podfolderze, np. po rozpakowaniu archiwum ZIP.

### Poprawki
- Dywidenda z instrumentu w walucie obcej nie blokuje już importu z XTB: „Dodaj ręcznie” otwiera wypełnione okno transakcji, a „Pomiń” ją pomija. Tak samo dodasz operacje, których import nie obsługuje.
- W oknach otwieranych z kreatora importu, np. „+ Nowy instrument…”, można znowu pisać: kreator nie zabiera im już kursora.
- Dane obligacji z MF i GUS pobierają się także na świeżo zainstalowanym Windowsie, który nie zna jeszcze certyfikatu tych stron, a gdy strona ma certyfikat, któremu Windows nie ufa, komunikat mówi o certyfikacie zamiast o połączeniu z internetem.

## 1.6.0 — 2026-11-01

### Nowe funkcje
- Przy zakupie wystarczy podać „Kwotę do wydania” i liczbę kupionych jednostek (np. 1000 zł i 0,00323494 BTC), a cena uzupełni się sama. Na koncie z PLN i walutą obcą walutę kwoty wybierasz z listy obok niej, co wybiera też, z jakiej gotówki płacisz.

### Poprawki
- Ranking kont oznacza najlepszą i najsłabszą wartość strzałką zamiast zieleni i czerwieni, więc najniższe prowizje nie wyglądają już jak zysk.
- Motyw Golden jest czytelniejszy: napisy na złotych przyciskach są ciemne, niewybrane okresy (1M, 3M, YTD…) i szare etykiety dobrze widać, a góry w menu nie zachodzą już na „Ustawienia” i „Pomoc”.
- Przycisk „+” nie zasłania już ostatnich wierszy strony: pod treścią zostaje na niego miejsce.

### Zmiany
- Dashboard porządkuje kafelki: na górze trzy najważniejsze liczby (wpłaty netto, niezrealizowany zysk, XIRR), pozostałe w zwartej liście pod nimi. Zysk jest zielony lub czerwony według znaku, a ikony mają jeden kolor zamiast przypadkowych.
- Strategie inwestycyjne mówią prościej: legenda wyjaśnia kolory wierszy, ikony „i” przy kolumnach „Różnica” i „Do celu” mówią, co znaczy plus i minus, a gdy samą wpłatą nie da się wrócić do celów, aplikacja podaje, która klasa nie ma celu i gdzie go ustawić.
- W Strategiach inwestycyjnych wiersz klasy lub instrumentu pod kursorem lekko zmienia kolor, więc w szerokim oknie łatwo trzymać się jednego wiersza.

## 1.5.1 — 2026-10-31

### Zmiany
- Okno „Cele instrumentów” w Strategiach pokazuje tylko instrumenty klasy, które posiadasz lub które mają już cel, w tej samej kolejności co w tabeli (od największej wartości); instrument jeszcze nieposiadany dodasz z listy „Dodaj instrument”.

## 1.5.0 — 2026-10-31

### Poprawki
- Poprawki wyglądu: w tabeli miesięcy Dochodu pasywnego i przy instrumentach w Strategiach kwoty stoją pod swoimi nagłówkami, w Ustawieniach zniknął jasny pas obok kart, kafelki mapy kont pokazują nazwę i wartość konta w łagodnym kolorze, nagłówek nie rośnie w czasie pobierania historii, ostatnią kartę można przewinąć spod przycisku „+”, a menu po przeładowaniu okna od razu podświetla otwartą zakładkę.

### Zmiany
- Zakładki wyglądają spójnie: każda zaczyna się takim samym nagłówkiem z przyciskami eksportu po prawej (wybór roku nazywa się teraz „Rok eksportu”), przyciski i zakładki Ustawień nie są pisane wersalikami, Strategie, Transakcje i Dochód stały mają swoje karty, kwoty ze znakiem są zielone lub czerwone także w Transakcjach, Podsumowaniu sprzedaży i Benchmarkach, a linki w motywie Golden są złote.
- Dopracowany wygląd: lżejsze linie w tabelach, niższe wiersze Benchmarków z podpisaną każdą nazwą na wykresie, łagodniejsze kolory pasm w Strategiach i czytelniejsze ostrzeżenia, puste sekcje z ikoną i przyciskiem, który prowadzi dalej, kafelki ułożone bez samotnego ostatniego, krótsza podpowiedź wyszukiwarki, „Wyceny” na Dashboardzie tylko przy błędach odświeżania i typ transakcji w jednej linii.

## 1.4.2 — 2026-10-31

### Zmiany
- Wybrane konto jest lepiej widoczne w obu motywach: w nagłówku i w ścieżce „Total › konto” ma obramowanie w kolorze akcentu, a na liście kont w przełączniku pasek z boku i wyróżnioną nazwę.

## 1.4.1 — 2026-10-31

### Nowe funkcje
- Okno „Pierwsze kroki” pokazuje u góry listę kroków ze znaczkiem ✓ przy tych już zrobionych (konto, transakcje, wyceny, w tym ceny ręczne; także na wcześniej założonym użytkowniku), przechodzi do kroku po kliknięciu i otwiera się na pierwszym niezrobionym; dopóki któryś czeka, w nagłówku widać przycisk „Pierwsze kroki 1/3” (do schowania krzyżykiem), a po zapisaniu transakcji wpisanej z tego okna okno wraca.

## 1.4.0 — 2026-10-30

### Nowe funkcje
- Import kryptowalut czyta też eksport CSV z Trezor Suite; jego opłata sieciowa wysyłki jest importowana jak opłata wypłaty z Binance, a przeniesienie bez pary w innych eksportach możesz przypisać do konta, pominąć albo zostawić na później.
- Do importu kryptowalut można wskazać jeden folder z eksportami z Binance, OKX i Trezora naraz (także w podfolderach): każde źródło ma swoje konto, całość zapisuje się jednym „Zastosuj”, wiersz z dwóch kopii pliku liczy się raz, a przeniesienie między giełdą a portfelem, które jest w obu eksportach, zapisuje się tylko raz, niezależnie od kolejności importu.
- Import kryptowalut otwiera okno, które prowadzi krok po kroku: jak pobrać eksporty, wybór folderu, kont i monet, proponowane wpłaty w dniach, w których zakupy zdjęłyby gotówkę konta poniżej zera (do odznaczenia), podgląd i wskazówki do ręcznych poprawek po imporcie; wpłaty są proponowane także dla historii zaimportowanej wcześniej.
- Gdy zapis (transakcji, importu, wersji roboczej, lokaty) zdejmuje gotówkę w PLN poniżej zera, obok ostrzeżenia pojawia się przycisk „Dodaj wpłaty uzupełniające”: otwiera okno z wpłatami w dniach, w których gotówki brakuje, dokładnie na brakującą kwotę, z polem do odznaczenia przy każdym koncie.
- „Cofnij” po usunięciu transakcji sprawdza, co zmieniło się od tamtej chwili na jej kontach: jeśli coś się zmieniło, przed przywróceniem pokazuje, co wróci, i wyjaśnia każdą różnicę (np. dodane w międzyczasie wpłaty uzupełniające, które po przywróceniu zawyżyłyby gotówkę), z możliwością przywrócenia razem z ich usunięciem. Pasek „Cofnij” nie znika, dopóki otwarte jest okno wpłat uzupełniających, a po jego zamknięciu ma znów pełny czas.
- Gdy nie ma jeszcze żadnej reguły cyklicznej, w Ustawieniach > Limity i reguły przycisk „Pierwsza reguła krok po kroku” otwiera okno z gotowymi przykładami (miesięczna wpłata na IKE lub IKZE, miesięczny zakup ETF, transfer gotówki między kontami albo własna): przykład wypełnia regułę, a przed zapisem widać najbliższe szkice oraz to, gdzie się pojawią i jak je zatwierdzić lub pominąć.
- Sprzedaż albo transfer papierów, który wymaga trochę więcej jednostek, niż było na koncie (np. opłata giełdy pobrana w monecie), nie blokuje już importu kryptowalut ani XTB: podgląd proponuje poprawkę zapisywaną razem z importem, a w oknie transakcji obok błędu można ją wybrać przy zapisie, edycji albo usunięciu. Do wyboru jest zakup brakujących jednostek po 0 zł albo po cenie sprzedaży, albo zmniejszenie liczby do tego, co było na koncie; okno pokazuje różnicę i to, jak każda opcja zmienia koszt i wynik, a przy różnicy powyżej 1% ostrzega, że raczej brakuje zakupu albo transferu, i niczego nie zaznacza.
- Przy pierwszym uruchomieniu, gdy nie ma jeszcze żadnego konta, okno „Pierwsze kroki” prowadzi przez start: czym jest KAPITA, dodanie kont (z typami i limitami wpłat na IKE i IKZE), skąd wziąć historię transakcji (import z XTB lub kryptowalut albo ręcznie), skąd biorą się wyceny i gdzie co znaleźć; po zamknięciu nie otwiera się już samo, a otworzysz je ponownie przyciskiem „Pierwsze kroki” w Ustawieniach > Konta.
- Import z XTB otwiera okno, które prowadzi krok po kroku: jakie zestawienia pobrać z xStation, wybór pliku albo folderu, rachunków i tickerów, potem uzgadnianie po jednej kategorii (różnice, tylko w XTB, tylko w aplikacji) z wyjaśnieniem każdego wyboru, proponowane wpłaty uzupełniające tam, gdzie wynik zdjąłby gotówkę konta poniżej zera (do odznaczenia), podgląd i wskazówki do ręcznych poprawek po imporcie.
- Przy zakupie obligacji skarbowych i w oknie zamiany przycisk „Jak wpisać obligacje?” (w oknie zamiany „Jak działa zamiana?”) otwiera okno z opisem serii (OTS, ROR, DOR, TOS, COI, EDO, ROS, ROD) i tego, jak każda wypłaca odsetki, z okresami odsetkowymi wybranej serii (oprocentowanie każdego okresu i jego źródło: plik MF, Twoja poprawka albo szacunek z inflacji lub stopy NBP), z wyjaśnieniem zamiany oraz listą tego, co porównać z wyciągiem.
- Przy wpłacie na IKE, IKZE lub OIPE okno transakcji pokazuje, ile jeszcze można wpłacić w tym roku, a przycisk „Jak działają limity?” wyjaśnia limity roku i to, co się do nich liczy. Nową wpłatę ponad limit można przyciskiem „Podziel wpłatę” zapisać jako dwie: do limitu i resztę na wybrane konto bez limitu (domyślnie to, na które wpłacałeś ostatnio).
- Przy każdym instrumencie w Ustawieniach > Instrumenty bez wyceny przycisk „?” otwiera okno, które prowadzi przez wybór źródła ceny: które źródła pasują do instrumentu, jak znaleźć jego symbol (z przykładami dla różnych giełd), sprawdzenie wpisanego symbolu przyciskiem „Sprawdź” i zapis źródła w instrumencie albo wpisanie ceny ręcznej.

### Poprawki
- Historia nie zawodzi już błędem „Sprzedaż bez pokrycia”, gdy papiery (np. kryptowaluta bez ceny z tego dnia) przeniesione na konto zostały na nim sprzedane tego samego dnia.

### Zmiany
- Import arkusza Inwestomat zniknął z Ustawień > Import: służył jednorazowemu przeniesieniu danych; import z XTB i kryptowalut zostaje bez zmian.

## 1.3.1 — 2026-10-29

### Poprawki
- Usunięcie użytkownika nie zawodzi już, gdy w chwili wylogowania działało jeszcze odświeżanie wycen albo historii: plik bazy jest zamykany od razu po zakończeniu tej pracy, więc folder użytkownika znika zamiast zostawać na liście.

## 1.3.0 — 2026-10-29

### Nowe funkcje
- Import z OKX czyta też plik Funding History: zakupy spoza zleceń Spot stają się transakcjami kupna, a wpłaty i wypłaty monet przenoszą papiery między kontem OKX a kontem portfela razem z datami i kosztami zakupu; gotówka w stablecoinach i przelewy wewnętrzne OKX są pomijane.

### Poprawki
- Import z OKX bierze dokładne ilości z pliku Trade Details (do 8 miejsc po przecinku) zamiast zaokrąglonych do 4 miejsc z Historii zleceń, więc sprzedaż nie przekracza już posiadanej ilości; zlecenie bez Trade Details trafia na listę z ostrzeżeniem.
- Usunięcie użytkownika czeka do 10 sekund na zwolnienie plików przez Windows (wcześniej 1,5 s), więc na wolnym albo obciążonym komputerze użytkownik i jego folder znikają, zamiast zostawać na liście po powrocie do ekranu logowania.

### Zmiany
- Opłata sieciowa wypłaty z Binance jest importowana jako sprzedaż tych monet w całości jako prowizja (zamiast trafiać na listę do wpisania ręcznie), więc konto giełdy nie zostaje z monetami, które zapłaciły opłatę.

## 1.2.0 — 2026-10-28

### Nowe funkcje
- W Ustawieniach, w zakładce Import, można wczytać eksport CSV z Binance albo OKX: po wyborze konta i instrumentu aplikacja pokazuje transakcje kupna i sprzedaży kryptowalut i zapisuje je po zatwierdzeniu. Ceny z Binance, który ich nie podaje, są pobierane z Yahoo z dnia transakcji, a USDC z OKX liczone jak USD po kursie NBP. Wypłaty z Binance są przenoszone na wskazane konto portfela razem z datami i kosztami zakupu; opłata sieciowa wypłaty trafia na listę do wpisania ręcznie.

## 1.1.3 — 2026-10-26

### Zmiany
- Wydanie sprawdzające automatyczną aktualizację z wersji 1.1.2; bez zmian w działaniu aplikacji.

## 1.1.2 — 2026-10-26

### Nowe funkcje
- KAPITA sprawdza w tle, czy na GitHubie jest nowsza wersja, i pod numerem wersji pokazuje „Dostępna wersja X”; kliknięcie pozwala zainstalować ją jednym przyciskiem: aplikacja pobiera instalator, zamyka się, aktualizuje i uruchamia ponownie, a dane zostają.

## 1.1.1 — 2026-10-26

### Zmiany
- Po wyeksportowaniu raportu lub pliku KAPITA mówi, gdzie on jest: w oknie aplikacji plik trafia do folderu Pobrane, a okienko pokazuje jego ścieżkę i przycisk „Pokaż w folderze”; w przeglądarce pojawia się potwierdzenie pobrania.

## 1.1.0 — 2026-10-26

### Nowe funkcje
- Wyniki mają przycisk „Raport roczny PDF” z wyborem roku (domyślnie ostatni zakończony): jeden plik A4 ze stroną tytułową oraz sekcjami Wyniki roku, Portfolio na koniec roku, Sprzedaże (FIFO) i Dochód pasywny, z liczbami takimi jak w plikach XLSX, dla wybranego konta lub wszystkich; to zestawienie pomocnicze, nie zeznanie podatkowe.
- Portfolio i Dochód pasywny mają przycisk „Eksportuj XLSX” z wyborem roku: Portfolio pokazuje pozycje i konta na koniec wybranego roku (dla bieżącego roku na dziś), a pozycja bez wyceny z tego dnia ma adnotację „brak wyceny” zamiast zgadniętej wartości; Dochód pasywny wypisuje otrzymane w roku dywidendy i odsetki; oba dotyczą wybranego konta lub wszystkich.
- Podsumowanie sprzedaży i Wyniki mają przycisk „Eksportuj XLSX” z wyborem roku (domyślnie ostatni zakończony): plik ma kwoty jako liczby i prawdziwe daty, dotyczy wybranego konta lub wszystkich i w nazwie ma raport, rok i konto; rok bez danych daje plik z informacją, że nie ma czego raportować.
- Dzwonek w nagłówku przypomina o tym, co czeka: szkice do zatwierdzenia (obligacje, lokaty, transakcje cykliczne), instrumenty bez wyceny po odświeżeniu, obligacje i lokaty zapadające w ciągu 30 dni oraz przekroczone limity wpłat; na dzwonku jest liczba nieprzeczytanych, znika po otwarciu listy i wraca, gdy przypomnienie się zmieni; dzwonek zastąpił liczniki „Do zatwierdzenia” w nagłówku.
- Wyszukiwarka w nagłówku (Ctrl+K) jest też paletą poleceń: wpisanie słowa (np. „portf”, „motyw”, „dyskr”) pokazuje pasujące polecenia, a samo „>” wszystkie: przejście do dowolnej zakładki, dodanie transakcji, przełączenie motywu lub trybu dyskrecji, odświeżenie wycen.
- Usunięcie transakcji nie pyta już o potwierdzenie: transakcja znika od razu, a przez kilka sekund na dole okna jest przycisk „Cofnij”, który przywraca ją na to samo miejsce.
- Przycisk oka w nagłówku włącza tryb dyskrecji: kwoty i wykresy się rozmywają (najechanie myszą je odsłania), a wybór jest zapamiętany.
- Okno transakcji jeszcze przed zapisem podpowiada, gdy na koncie zabraknie gotówki na zakup lub wypłatę, i ile saldo spadnie poniżej zera; przy zakupie za gotówkę w walucie obcej proponuje zapłatę w złotych z przewalutowaniem.
- Konto przyjmuje tylko instrumenty swojego rodzaju: okno transakcji przy zakupie pokazuje tylko dozwolone instrumenty i odmawia reszty (np. obligacji skarbowych na koncie Regular, złota fizycznego na koncie Obligacje), a import i potwierdzane szkice ostrzegają zamiast odmawiać.
- Aplikacja ma użytkowników: ekran logowania (pseudonim i hasło) przy każdym starcie, osobne dane dla każdego i przełączanie użytkownika w menu awatara; dotychczasowe dane trafiają do pierwszego utworzonego użytkownika.
- Karta instrumentu pokazuje dla funduszy i ETF-ów TER, wielkość funduszu i emitenta według Yahoo (tylko to, co Yahoo podaje), a "Dodaj jako instrument" uzupełnia pusty TER.
- Karta polskiego funduszu, PPK lub ETF-u z GPW pokazuje TFI, grupę i benchmark według analizy.pl (tylko to, co analizy.pl podaje).
- Karta funduszu lub ETF-u pokazuje jego dziesięć największych składników z udziałami (Yahoo, a dla polskich funduszy i PPK analizy.pl wraz z dniem stanu).
- Wykres, ceny i stopy zwrotu na Karcie instrumentu można przełączyć na inną walutę (PLN, EUR, USD); ceny są przeliczane kursami NBP z dnia notowania.
- Awatar z inicjałami i pseudonimem w prawym górnym rogu otwiera menu: Ustawienia, motyw, Pomoc i przełączenie użytkownika; przycisk motywu przeniósł się do tego menu.
- W Ustawieniach jest sekcja Użytkownik: zmiana pseudonimu i hasła oraz usunięcie użytkownika razem z jego folderem i kopiami zapasowymi.
- W nagłówku jest przycisk „Wesprzyj”, który otwiera stronę buycoffee.to w przeglądarce.
- Wyszukiwarka w nagłówku znajduje typ obligacji skarbowych po kodzie (np. EDO) lub okresie (np. „10-letnie”); jego karta pokazuje bieżącą ofertę MF, Twoje serie tego typu i przycisk „Kup”, który otwiera zakup obligacji.
- Ustawienia są podzielone na sekcje (Konta, Klasy aktywów, Instrumenty, Import i inne) z przyciskami u góry; pokazują tylko wybraną sekcję, więc nie trzeba przewijać całej strony.

### Poprawki
- Żółty przycisk dodawania transakcji jest zawsze na wierzchu, więc karty (np. w Dochodzie pasywnym) już go nie zasłaniają.
- Klawisz Esc zamyka okna, które można przeciągać (np. dodawanie transakcji), od najnowszego; otwarta lista rozwijana najpierw zamyka się sama.
- Górny pasek z wyszukiwarką ma pełne tło, więc przewijana treść nie nachodzi już na napisy w pasku.
- W motywie Golden pytania w Pomocy mają ciemne tło zamiast białego, więc są czytelne.

### Zmiany
- „Wyceny” w nagłówku pokazują dzień i miesiąc ostatniego odświeżenia (np. „09.10, 18:05”), żeby nagłówek mieścił się w jednym rzędzie.
- Przycisk „Wesprzyj” w nagłówku pokazuje w węższym oknie (poniżej 1440 px) samą ikonę, żeby nagłówek mieścił się w jednej linii.
- Ustawienia nie pokazują już sekcji „Źródła wycen” z kluczem API Stooq, bo klucz nie jest potrzebny (historia działa na Yahoo); zniknęło też pytanie o klucz z Pomocy.

## 1.0.1 — 2026-10-20

### Nowe funkcje
- Wyszukiwarka w nagłówku znajduje instrumenty po nazwie, ISIN lub symbolu i otwiera Kartę instrumentu z wykresem notowań.
- Nowy wygląd Dashboardu i motyw Golden, przełączany przyciskiem w nagłówku.
- Sentencja dnia na Dashboardzie i w menu.
- Kliknięcie numeru wersji pod logo pokazuje historię zmian, a po aktualizacji aplikacja raz pokazuje, co nowego.
- Rodzaj instrumentu (ETF, ETC, Fundusz, Kryptowaluta i inne): ustawiany automatycznie przy dodawaniu, z sekcjami i wyszukiwarką w Ustawieniach oraz grupowaniem pozycji w Portfolio.

### Poprawki
- W motywie Golden czytelne są pasma Strategii inwestycyjnej, mapa Kont, wyróżnione pole Konto, teksty zysków, strat i ostrzeżeń oraz podświetlony wiersz.
- Pole Konto w oknach lokaty i reguły cyklicznej ma ten sam kolor co w oknie transakcji.

### Zmiany
- Przycisk „+” dodawania transakcji nie jest pokazywany na Dashboardzie.
- Zakładki z danymi zajmują całą szerokość okna, do 1536 pikseli.

## 1.0.0 — 2026-10-19

Pierwsze wydanie.

### Nowe funkcje
- Transakcje na wielu Kontach (także IKE, IKZE i OKI) oraz Portfolio z pozycjami, partiami i saldem gotówki.
- Automatyczne wyceny z Yahoo, Bossy, Bankiera i analizy.pl, historia notowań ze Stooq oraz kursy walut NBP.
- Obligacje skarbowe: Serie, wycena, przedterminowy wykup, zapadalność i kalendarz odsetek.
- Dashboard, Historia portfela i Wyniki z wykresami, stopą zwrotu i wynikiem realnym.
- Strategie inwestycyjne, Benchmarki, Podsumowanie sprzedaży i kalendarz dochodu pasywnego.
- Import transakcji z XTB i z arkusza oraz Uzgadnianie z wyciągiem.
- Limity wpłat na IKE, IKZE i OKI, lokaty terminowe i Reguły cykliczne.
- Instalator dla Windows z kopią zapasową bazy przy każdym starcie.
