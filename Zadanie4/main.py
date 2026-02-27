#Mateusz Majecki 7860 https://github.com/matsukoshiii/SIS5.git
import math

OSTATNIA_CYFRA_INDEKSU = 0 

tau_init = 1.0  # Początkowy feromon
alpha = 1.0     # Wpływ feromonu
beta = 2.0      # Wpływ odległości (heurystyka)
rho = 0.5       # Współczynnik parowania
Q = 1.0         # Stała do aktualizacji feromonu

is_even = OSTATNIA_CYFRA_INDEKSU % 2 == 0
if is_even:
    points = {'A': (2, 3), 'B': (5, 1), 'C': (4, 7), 'D': (7, 7), 'E': (7, 3)}
else:
    points = {'A': (1, 2), 'B': (3, 1), 'C': (3, 6), 'D': (6, 7), 'E': (5, 2)}


if OSTATNIA_CYFRA_INDEKSU in [0, 1]: start_node = 'A'
elif OSTATNIA_CYFRA_INDEKSU in [2, 3]: start_node = 'B'
elif OSTATNIA_CYFRA_INDEKSU in [4, 5]: start_node = 'C'
elif OSTATNIA_CYFRA_INDEKSU in [6, 7]: start_node = 'D'
elif OSTATNIA_CYFRA_INDEKSU in [8, 9]: start_node = 'E'

nodes = list(points.keys())

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

pheromones = { (i, j): tau_init for i in nodes for j in nodes if i != j }
distances = { (i, j): distance(points[i], points[j]) for i in nodes for j in nodes if i != j }

print(f"--- KONFIGURACJA ---")
print(f"Ostatnia cyfra indeksu: {OSTATNIA_CYFRA_INDEKSU} ({'Parzysta' if is_even else 'Nieparzysta'})")
print(f"Zestaw punktów: {points}")
print(f"Punkt startowy: {start_node}\n")

current_node = start_node
unvisited = [n for n in nodes if n != current_node]
tour = [current_node]

print("--- ETAP 1: BUDOWANIE TRASY ---")
while unvisited:
    print(f"\nObecny punkt: {current_node}")
    print(f"Nieodwiedzone: {unvisited}")
    
    probabilities = {}
    denominators = {}

    for next_node in unvisited:
        tau = pheromones[(current_node, next_node)]
        eta = 1.0 / distances[(current_node, next_node)]
        numerator = (tau ** alpha) * (eta ** beta)
        denominators[next_node] = numerator
        print(f"  Opcja {next_node}: Odległość={distances[(current_node, next_node)]:.3f}, \u03B7={eta:.3f}, Licznik (\u03C4^\u03B1 * \u03B7^\u03B2) = {numerator:.5f}")
    
    sum_denominator = sum(denominators.values())

    best_next_node = None
    max_prob = -1
    
    for next_node in unvisited:
        prob = denominators[next_node] / sum_denominator
        probabilities[next_node] = prob
        print(f"  -> Prawdopodobieństwo wyboru {next_node} = {prob*100:.2f}%")

        if prob > max_prob:
            max_prob = prob
            best_next_node = next_node
            
    print(f"WYBÓR: Mrówka wybiera punkt {best_next_node} (najwyższe prawdopodobieństwo).")
    
    tour.append(best_next_node)
    unvisited.remove(best_next_node)
    current_node = best_next_node

tour.append(start_node)
print(f"\nPełna trasa mrówki: {' -> '.join(tour)}")

tour_length = sum(distances[(tour[i], tour[i+1])] for i in range(len(tour)-1))
print(f"Długość trasy (L): {tour_length:.3f}")

print("\n--- ETAP 2: AKTUALIZACJA FEROMONÓW ---")
delta_tau = Q / tour_length
print(f"Dodawany feromon (\u0394\u03C4 = Q / L): 1 / {tour_length:.3f} = {delta_tau:.5f}")

tour_edges = []
for i in range(len(tour)-1):
    u, v = tour[i], tour[i+1]
    tour_edges.append((u, v))
    tour_edges.append((v, u)) 

print("\nKońcowe poziomy feromonów na krawędziach:")
processed_edges = set()

for i in nodes:
    for j in nodes:
        if i != j and (j, i) not in processed_edges:

            current_tau = pheromones[(i, j)]
            new_tau = (1 - rho) * current_tau

            if (i, j) in tour_edges:
                new_tau += delta_tau
                status = " (Na trasie: parowanie + dodanie)"
            else:
                status = " (Poza trasą: tylko parowanie)"

            pheromones[(i, j)] = new_tau
            pheromones[(j, i)] = new_tau
            processed_edges.add((i, j))
            
            print(f"  Krawędź {i}-{j}: {new_tau:.5f} {status}")