import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

wielkosc = ctrl.Antecedent(np.arange(0, 11, 1), 'wielkosc_guza')

dawka = ctrl.Antecedent(np.arange(0, 1001, 1), 'dawka_promieniowania')

czas = ctrl.Consequent(np.arange(0, 21, 1), 'czas_naswietlania')

# Wielkość guza
wielkosc['maly'] = fuzz.trapmf(wielkosc.universe, [0, 0, 2, 4])
wielkosc['sredni'] = fuzz.trapmf(wielkosc.universe, [2, 4, 6, 8])
wielkosc['duzy'] = fuzz.trapmf(wielkosc.universe, [6, 8, 10, 10])

# Dawka promieniowania (Moc)
dawka['niska'] = fuzz.trapmf(dawka.universe, [0, 0, 200, 400])
dawka['srednia'] = fuzz.trapmf(dawka.universe, [200, 400, 600, 800])
dawka['wysoka'] = fuzz.trapmf(dawka.universe, [600, 800, 1000, 1000])

# Czas naświetlania (Wyjście)
czas['krotki'] = fuzz.trapmf(czas.universe, [0, 0, 5, 10])
czas['sredni'] = fuzz.trapmf(czas.universe, [5, 8, 12, 15])
czas['dlugi'] = fuzz.trapmf(czas.universe, [12, 15, 20, 20])


rule1 = ctrl.Rule(wielkosc['maly'] & dawka['niska'], czas['sredni'])
rule2 = ctrl.Rule(wielkosc['maly'] & dawka['srednia'], czas['krotki'])
rule3 = ctrl.Rule(wielkosc['maly'] & dawka['wysoka'], czas['krotki'])

rule4 = ctrl.Rule(wielkosc['sredni'] & dawka['niska'], czas['dlugi'])
rule5 = ctrl.Rule(wielkosc['sredni'] & dawka['srednia'], czas['sredni'])
rule6 = ctrl.Rule(wielkosc['sredni'] & dawka['wysoka'], czas['krotki'])

rule7 = ctrl.Rule(wielkosc['duzy'] & dawka['niska'], czas['dlugi'])
rule8 = ctrl.Rule(wielkosc['duzy'] & dawka['srednia'], czas['dlugi'])
rule9 = ctrl.Rule(wielkosc['duzy'] & dawka['wysoka'], czas['sredni'])


sterownik_naswietlania = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
symulacja = ctrl.ControlSystemSimulation(sterownik_naswietlania)


input_wielkosc = 7.0
input_dawka = 300.0


symulacja.input['wielkosc_guza'] = input_wielkosc
symulacja.input['dawka_promieniowania'] = input_dawka


symulacja.compute()


wynik_czas = symulacja.output['czas_naswietlania']


print(f"--- WYNIK SYMULACJI STERNIKA ROZMYTEGO ---")
print(f"Wejście: Wielkość guza = {input_wielkosc} cm")
print(f"Wejście: Dawka promieniowania = {input_dawka} jednostek")
print(f"Obliczony czas naświetlania: {wynik_czas:.2f} minut")


czas.view(sim=symulacja)
plt.show()