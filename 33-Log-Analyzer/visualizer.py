import matplotlib.pyplot as plt

def plot_status(status_counter):

    codes = list(status_counter.keys())
    counts = list(status_counter.values())

    plt.bar(codes, counts)

    plt.title("HTTP Status Code Distribution")
    plt.xlabel("Status Code")
    plt.ylabel("Requests")

    plt.show()