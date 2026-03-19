from circles_stats import has_intersection
from circles_intersection_draw import draw_data

# definice kružnic jako slovníky
k1 = {"x": 2, "y": 2, "r": 3}
k2 = {"x": 6, "y": 5, "r": 2}

# zavolání funkce
prunik, pocet = has_intersection(k1, k2)

# výpis výsledku
if prunik:
    print(f"Kružnice se protínají, počet průniků: {pocet}")
else:
    print("Kružnice se neprotínají")