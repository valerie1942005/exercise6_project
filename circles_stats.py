# import math
# def vzdalenost_stredu(x1, x2, y1, y2):
#     d = math.sqrt((x2-x1)**2+(y2-y1)**2)
#     return d
# def soucet_polomeru(r1, r2):
#     r=r1+r2
#     return r
# def pocet_pruniku(d, r):
#     if d>r:
#         return "Průnik: False, 0 průniků"
#     if math.isclose(d, r):
#         return "Průnik: True, 1 průnik"
#     if d<r:
#         return "Průnik: True, 2 průniky"
# # d = vzdalenost_stredu(2, 6, 2, 5)
# # r=soucet_polomeru(3,2)
# # p = pocet_pruniku(d, r)
# # print(p)
import math

def vzdalenost_stredu(x1, x2, y1, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def soucet_polomeru(r1, r2):
    return r1 + r2

def pocet_pruniku(d, r):
    if d > r:
        return False, 0
    if math.isclose(d, r):
        return True, 1
    if d < r:
        return True, 2

def has_intersection(c1, c2):
    d = vzdalenost_stredu(c1["x"], c2["x"], c1["y"], c2["y"])
    r = soucet_polomeru(c1["r"], c2["r"])
    return pocet_pruniku(d, r)