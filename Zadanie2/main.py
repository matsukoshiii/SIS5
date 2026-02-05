import random
#Mateusz Majecki 7860 https://github.com/matsukoshiii/SIS5.git

class PlecakGA:
    def __init__(
        self,
        plik_dane,
        populacja_startowa=6,
        szansa_krzyzowania=0.8,
        szansa_mutacji=0.2,
    ):
        # Parametry algorytmu
        self.pop_size = populacja_startowa
        self.p_cross = szansa_krzyzowania
        self.p_mut = szansa_mutacji
        self.generations = 50  # Ile pokoleń mielimy

        # Wczytanie danych z pliku - trochę rzeźbienia stringów
        self.items = []
        try:
            with open(plik_dane, "r") as f:
                lines = f.readlines()
                ids = lines[0].strip().split()
                wagi = list(map(int, lines[1].strip().split()))
                wartosci = list(map(int, lines[2].strip().split()))
                self.max_waga = int(lines[3].strip())

                # Robimy listę słowników, żeby było wygodniej operować
                for i in range(len(ids)):
                    self.items.append(
                        {"id": ids[i], "waga": wagi[i], "wartosc": wartosci[i]}
                    )
            print(
                f"Dane wczytane: {len(self.items)} przedmiotów, max waga: {self.max_waga}"
            )
        except FileNotFoundError:
            print("Błąd: Nie ma pliku dane.txt!")
            exit()

        self.chromosom_len = len(self.items)
        self.populacja = self.init_populacja()

    # Tworzymy losową populację początkową (0 lub 1 dla każdego przedmiotu)
    def init_populacja(self):
        return [
            [random.randint(0, 1) for _ in range(self.chromosom_len)]
            for _ in range(self.pop_size)
        ]

    # Funkcja Fitness - serce algorytmu
    def oblicz_fitness(self, osobnik):
        waga_sum = 0
        wartosc_sum = 0
        for i, gen in enumerate(osobnik):
            if gen == 1:
                waga_sum += self.items[i]["waga"]
                wartosc_sum += self.items[i]["wartosc"]

        # Kara za przekroczenie wagi - rozwiązanie niedopuszczalne
        if waga_sum > self.max_waga:
            return 0
        return wartosc_sum

    # Pomocnicza do wyciągania wagi (potrzebna przy wyświetlaniu wyników)
    def oblicz_wage(self, osobnik):
        return sum(self.items[i]["waga"] for i, gen in enumerate(osobnik) if gen == 1)

    # Metoda selekcji: Koło Ruletki (Roulette Wheel)
    # Zgodnie z instrukcją - liczymy prawdopodobieństwo i losujemy
    def selekcja_ruletka(self, oceniona_populacja):
        suma_fitness = sum(ocena for ocena, _ in oceniona_populacja)

        # Zabezpieczenie przed dzieleniem przez 0 jak same zera wyjdą
        if suma_fitness == 0:
            return random.choice(oceniona_populacja)[1]

        pick = random.uniform(0, suma_fitness)
        current = 0
        for fitness, osobnik in oceniona_populacja:
            current += fitness
            if current > pick:
                return osobnik
        return oceniona_populacja[-1][1]

    # Metoda selekcji: Turniejowa (alternatywa, jak w PDF)
    def selekcja_turniej(self, oceniona_populacja, k=3):
        # Wybieramy k losowych i bierzemy najlepszego
        turniej = random.sample(oceniona_populacja, k)
        najlepszy = max(turniej, key=lambda x: x[0])
        return najlepszy[1]

    # Krzyżowanie jednopunktowe
    def krzyzowanie(self, r1, r2):
        if random.random() < self.p_cross:
            # Losujemy punkt cięcia (nie na brzegach)
            punkt = random.randint(1, self.chromosom_len - 1)
            dziecko1 = r1[:punkt] + r2[punkt:]
            dziecko2 = r2[:punkt] + r1[punkt:]
            return dziecko1, dziecko2
        return r1, r2

    # Mutacja - negacja bitu z małym prawdopodobieństwem
    def mutacja(self, osobnik):
        zmutowany = []
        for gen in osobnik:
            if random.random() < self.p_mut:
                zmutowany.append(1 - gen)  # flip bitu
            else:
                zmutowany.append(gen)
        return zmutowany

    # Główna pętla
    def uruchom(self):
        print("\nStart algorytmu...")

        for gen in range(self.generations):
            # 1. Ocena populacji
            oceniona = [(self.oblicz_fitness(os), os) for os in self.populacja]

            # Sortujemy żeby łatwo znaleźć elity (od najlepszego)
            oceniona.sort(key=lambda x: x[0], reverse=True)

            best_fitness, best_chrom = oceniona[0]

            # Logowanie co 10 pokoleń żeby nie śmiecić
            if gen % 10 == 0 or gen == self.generations - 1:
                print(f"Generacja {gen}: Najlepszy Fitness = {best_fitness}")

            # 2. Selekcja Elitarna - przepisujemy najlepszego bez zmian
            nowa_populacja = [best_chrom]

            # 3. Resztę populacji dobieramy ruletką i krzyżujemy
            while len(nowa_populacja) < self.pop_size:
                # Wybieramy rodziców (tutaj używam ruletki, można zmienić na turniej)
                rodzic1 = self.selekcja_ruletka(oceniona)
                rodzic2 = self.selekcja_ruletka(oceniona)

                # Krzyżowanie
                d1, d2 = self.krzyzowanie(rodzic1, rodzic2)

                # Mutacja
                d1 = self.mutacja(d1)
                d2 = self.mutacja(d2)

                nowa_populacja.append(d1)
                if len(nowa_populacja) < self.pop_size:
                    nowa_populacja.append(d2)

            self.populacja = nowa_populacja

        # Podsumowanie wyników po pętli
        finalna_ocena = [(self.oblicz_fitness(os), os) for os in self.populacja]
        best_score, best_solution = max(finalna_ocena, key=lambda x: x[0])

        print("\n--- WYNIK KOŃCOWY ---")
        print(f"Najlepsza wartość plecaka: {best_score}")
        print(f"Waga plecaka: {self.oblicz_wage(best_solution)} / {self.max_waga}")
        print(f"Chromosom: {best_solution}")
        print("Wybrane przedmioty (ID):")
        wybrane = [self.items[i]["id"] for i, g in enumerate(best_solution) if g == 1]
        print(", ".join(wybrane))


if __name__ == "__main__":
    ga = PlecakGA("dane.txt")
    ga.uruchom()
