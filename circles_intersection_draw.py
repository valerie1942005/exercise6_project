import matplotlib.pyplot as plt
def draw_data(k1, k2):


    fig, ax = plt.subplots()  # připravení okna pro vykreslení

    k1 = plt.Circle((0, 0), 2, fill=False, color="blue")  # vytvoření kružnice
    k2 = plt.Circle((0, 0), 2, fill=False, color="blue")  # vytvoření kružnice

    ax.add_patch(k1)  # přidání kružnice do okna
    ax.add_patch(k2)  # přidání kružnice do okna

    ax.set_xlim(-5, 5)  # nastavení rozsahu os, aby bylo vidět celý graf
    ax.set_ylim(-5, 5)

    ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
    plt.show()  # zobrazení okna s kružnicí




  




