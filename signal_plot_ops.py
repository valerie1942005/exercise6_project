import matplotlib.pyplot as plt
def load_signal_from_txt(path):
    values=[]
    with open("ekg_signal.txt", mode="r") as file:
        # content = file.read()
        for line in file:
            values.append(float(line.strip()))
    return values
def signal_min(values):
    return min(values)
def signal_max(values):
    return max(values)
def signal_avg(values):
    return sum(values/ len(values))
def plot_signal(values):
    plt.plot(values)
    plt.show()

if __name__ == "__main__":
    data= load_signal_from_txt("ekg_signal.txt")
    print(f"min: {signal_min(data)}")
    print(f"max: {signal_max(data)}")
    plot_signal(data)


