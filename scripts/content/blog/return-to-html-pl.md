Niedawno przeczytałem publikację specjalisty SEO, który opisał swoją decyzję o całkowitej rezygnacji z systemów zarządzania treścią i przeniesieniu wszystkich swoich stron internetowych na zwykły HTML. Mowa o kilku tysiącach podstron zarządzanych przy pomocy sztucznej inteligencji i automatyzacji.

Pisał o własnych wątpliwościach, oporze przed porzuceniem znanych narzędzi, a ostatecznie także o zadowoleniu z rezultatów. Według jego relacji strony stały się szybsze, a ich utrzymanie i rozwój znacznie prostsze.

Czytając tę publikację, wróciłem myślami do lat 2019–2020, kiedy uczyłem się na kursie Full Stack Developer w szkole GoIT.

Zacząłem zastanawiać się, dlaczego rozwiązania, od których kiedyś zaczynało się tworzenie stron internetowych, ponownie są postrzegane jako perspektywiczny kierunek technologiczny.

I czy rzeczywiście odkrywamy coś nowego?

## Tego uczono nas już w 2019 roku

Podczas nauki w GoIT jednym z wykładowców, którego wyjaśnienia szczególnie zapamiętałem, był Oleksandr Repeta. Obecnie jest dyrektorem technologicznym GoIT oraz autorem programu kursu Full Stack.

Kiedy rozpoczynaliśmy naukę HTML, nieustannie podkreślał znaczenie semantyki.

Nie wystarczyło stworzyć strony zgodnej wizualnie z projektem graficznym. Należało właściwie zbudować dokument, określić przeznaczenie poszczególnych elementów, zachować logiczną hierarchię nagłówków i poprawnie wykorzystywać znaczniki `header`, `main`, `nav`, `section`, `article`, `footer` oraz inne elementy HTML.

Szczególną uwagę poświęcaliśmy tekstom alternatywnym obrazów, podpisom, odnośnikom, przyciskom i dostępności.

Uczono nas tworzyć strony zrozumiałe nie tylko dla osób widzących ekran, lecz także dla wyszukiwarek oraz osób z niepełnosprawnością wzroku korzystających z czytników ekranu.

W 2019 roku nie rozmawialiśmy o GEO, wyszukiwaniu generatywnym ani optymalizacji stron dla dużych modeli językowych. Po prostu uczyliśmy się poprawnie pisać HTML.

Dzisiaj coraz częściej wracam do tych lekcji.

## Dlaczego kiedyś odchodziliśmy od zwykłego HTML

Pierwsze strony internetowe były stosunkowo prostymi dokumentami. Z czasem rosła liczba podstron, a wraz z nią trudność zarządzania treścią.

Pojawiły się systemy CMS, bazy danych, szablony, wtyczki i panele administracyjne.

Był to naturalny kierunek rozwoju. Firmy potrzebowały możliwości aktualizowania informacji bez ciągłego angażowania programisty. Programiści potrzebowali narzędzi do centralnego zarządzania dużymi projektami.

Systemy CMS rozwiązywały rzeczywisty problem i nadal skutecznie go rozwiązują.

Jednak w wielu projektach wraz z wygodą pojawiła się dodatkowa złożoność: zależności, aktualizacje, konflikty wtyczek, bezpieczeństwo, pamięć podręczna i wydajność.

W przypadku złożonego produktu cyfrowego taka architektura może być całkowicie uzasadniona. Czy jednak zawsze potrzebuje jej strona informacyjna, katalog usług lub blog ekspercki?

Dawniej rezygnacja z CMS mogła oznaczać więcej pracy ręcznej. Dzisiaj sztuczna inteligencja w połączeniu ze skryptami generującymi strony zmienia tę zależność.

[[RETURN_HTML_DIAGRAM_1]]

## Dlaczego nadal korzystam z HTML, CSS i JavaScript

Podstawą projektów, nad którymi pracuję, pozostają HTML, CSS i JavaScript.

Wraz z rozwojem projektów zmieniały się sposoby zarządzania treścią, automatyzacja, struktury danych i narzędzia programistyczne. Fundament pozostał jednak taki sam.

Mogę centralnie zmienić szablon, zaktualizować metadane, dodać dane strukturalne lub wygenerować dziesiątki stron w kilku językach. Końcowym rezultatem pozostaje zwykły dokument HTML dostępny dla przeglądarki i robota wyszukiwarki.

Nie muszę budować skomplikowanej infrastruktury serwerowej wyłącznie po to, aby wyświetlić artykuł, opis usługi lub informacje o wykonanej naprawie.

Nie oznacza to, że statyczny HTML automatycznie zapewnia lepsze pozycje w Google. Dobrze wykonana strona oparta na CMS również może być szybka, dostępna i poprawna semantycznie.

Jednak w przypadku wielu projektów informacyjnych i komercyjnych architektura statyczna pozwala ograniczyć liczbę potencjalnych problemów jeszcze przed ich wystąpieniem.

Obserwując dzisiaj specjalistów powracających do HTML, znajduję dodatkowe argumenty przemawiające za podejściem, które stosowałem od początku.

## Semantyka, dostępność i sztuczna inteligencja

Wyobraźmy sobie dwie strony wyglądające identycznie.

Pierwsza składa się głównie z uniwersalnych kontenerów `div`, których przeznaczenie wynika z klas CSS i rozmieszczenia wizualnego.

Druga posiada logiczną strukturę dokumentu. Główna treść znajduje się w `main`, nawigacja w `nav`, samodzielna publikacja w `article`, poszczególne części mają odpowiednie nagłówki, a obrazy przekazujące informacje posiadają teksty alternatywne.

Dla osoby widzącej ekran różnica może być niezauważalna.

Dla czytników ekranu i innych systemów korzystających ze struktury dokumentu może być istotna.

Sam znacznik `div` nie jest błędem. Problem pojawia się wtedy, gdy uniwersalny kontener zastępuje element, który dokładniej określa znaczenie treści.

W maju 2026 roku Google opublikował zalecenia dotyczące optymalizacji stron pod kątem generatywnych funkcji wyszukiwania. Ponownie zwrócono w nich uwagę na semantyczny HTML, dostępność, wartościową treść i wygodę korzystania ze stron.

Google nie wymaga idealnego kodu HTML jako warunku indeksowania. Poprawna struktura pozostaje jednak ważnym elementem jakości tworzenia stron internetowych.

Czytając te zalecenia, przypominam sobie to, czego uczono nas w GoIT siedem lat temu.

Technologie się zmieniły. Pojawiły się nowe sposoby wyszukiwania informacji, ale znaczenie podstawowych zasad nie zniknęło.

[[RETURN_HTML_DIAGRAM_2]]

## Czy design staje się mniej ważny?

Ostatnio dużo zastanawiam się nad tym, ile czasu poświęcam projektowaniu stron internetowych.

Rozmieszczenie przycisków, proporcje sekcji, kolejność kart, typografia, odstępy, kolory i zachowanie elementów na urządzeniach mobilnych.

Czasami zmiana jednego komponentu zajmuje więcej czasu niż przygotowanie i opublikowanie nowego materiału informacyjnego.

Jednocześnie użytkownicy coraz częściej otrzymują odpowiedzi bezpośrednio w interfejsach sztucznej inteligencji. Mogą dowiedzieć się czegoś o firmie, jej usługach, cenach lub doświadczeniu bez odwiedzania strony głównej.

W takim przypadku korzystają z informacji o firmie, ale nie z designu jej witryny.

Dla mnie jest to powód do ponownego przemyślenia priorytetów.

Jeżeli tworzę techniczną bazę wiedzy, być może więcej wartości przyniesie dodanie rzeczywistych przykładów, zdjęć, pomiarów, opisów usterek i wyników napraw niż kolejna zmiana animacji kart.

Nie oznacza to jednak, że design staje się zbędny.

Osoba, która odwiedzi stronę po rekomendacji sztucznej inteligencji, powinna łatwo znaleźć informacje, ocenić profesjonalizm firmy, skontaktować się z nią lub skorzystać z jej usług.

Design pozostaje częścią doświadczenia użytkownika. Nie jest już jednak jedynym sposobem prezentowania informacji o przedsiębiorstwie.

## Od strony internetowej do cyfrowej bazy wiedzy

Pracując nad projektami Raccoon SEO Studio, coraz częściej postrzegam stronę internetową jako część większego systemu informacyjnego.

W Laser Tech Service każda udokumentowana naprawa może zawierać model urządzenia, opis usterki, jej przyczynę, zakres wykonanych prac, miejsce naprawy i uzyskany rezultat.

W Gloss Garage informacje o realizacjach obejmują model samochodu, rodzaj uszkodzenia, czas naprawy i jej koszt.

W Expres Polish strona jest stopniowo rozwijana o materiały edukacyjne i interaktywne testy.

Projekty te mają różny design, różne grupy odbiorców i różne cele biznesowe.

Łączy je jednak potrzeba tworzenia, porządkowania, przechowywania i regularnego aktualizowania informacji.

HTML staje się w tej architekturze jednym ze sposobów prezentowania wiedzy.

Obok niego mogą istnieć dokumenty Markdown, strukturalne dane JSON, katalogi informacyjne i inne formaty wykorzystywane do automatyzacji lub integracji z zewnętrznymi systemami.

Ważne jest zachowanie spójności wszystkich tych reprezentacji informacji.

## GEO: nowa dyscyplina czy kontynuacja technicznego SEO?

Autor publikacji, która skłoniła mnie do tych przemyśleń, opisywał również eksperymenty związane z widocznością w systemach AI. Według jego obserwacji rezultaty niektórych eksperymentów można zobaczyć znacznie szybciej niż w tradycyjnym wyszukiwaniu.

To interesujący obszar badań. Rozróżniałbym jednak jednorazowe pojawienie się informacji w odpowiedzi AI od stabilnej obecności marki wśród rekomendowanych źródeł.

Możliwość skłonienia modelu językowego do powtórzenia określonego twierdzenia nie oznacza jeszcze uzyskania długoterminowej przewagi konkurencyjnej.

Zwłaszcza gdy twierdzenie nie jest prawdziwe.

Bardziej interesuje mnie to, czy firma może systematycznie tworzyć informacje na tyle użyteczne i wiarygodne, aby były wykorzystywane jako źródło podczas generowania odpowiedzi.

Właśnie tutaj dostrzegam związek między SEO, AEO i GEO.

Google wskazuje, że podstawowe zasady SEO pozostają aktualne w generatywnych funkcjach wyszukiwania. Specjalne znaczniki ani osobne pliki dla AI nie są warunkiem pojawienia się w takich odpowiedziach.

Nie traktuję więc GEO jako powodu do rezygnacji z klasycznego technicznego SEO. Postrzegam je raczej jako rozszerzenie zadań stojących przed programistami i specjalistami SEO.

## Nie wracamy do przeszłości

Nie uważam, że wszystkie strony powinny zrezygnować z CMS ani że przyszłość web developmentu ogranicza się do statycznego HTML.

Sklepy internetowe, produkty SaaS, panele użytkowników i złożone aplikacje interaktywne mają inne wymagania architektoniczne.

Dzisiaj możemy jednak stosować prostsze rozwiązania technologiczne tam, gdzie wcześniej złożoność była potrzebna do wygodnego zarządzania treścią.

Sztuczna inteligencja może wspierać utrzymywanie szablonów, generowanie stron, pracę z dużymi zbiorami informacji i automatyzację rutynowych operacji.

Dzięki temu zwykły HTML ponownie staje się atrakcyjnym wyborem również dla dużych projektów informacyjnych.

Podoba mi się ten technologiczny paradoks. Jedna z najnowocześniejszych technologii prowadzi nas z powrotem do jednej z najstarszych technologii internetu.

Nie dlatego, że utraciliśmy możliwość tworzenia skomplikowanych systemów, lecz dlatego, że w wielu przypadkach możemy już zrezygnować z niepotrzebnej złożoności.

Chciałbym w tym miejscu podziękować Oleksandrowi Repecie oraz szkole GoIT za to, że w latach 2019–2020 uczono nas zaczynać od fundamentów.

Semantyki, dostępności, logicznej struktury dokumentu i szacunku dla użytkownika.

Siedem lat później nadal stosuję te zasady w swojej pracy.

Tyle że dzisiaj z rezultatów tej pracy korzystają również systemy sztucznej inteligencji.

---
