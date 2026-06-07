import matplotlib.pyplot as plt


def create_bar_chart(labels, values, filename):

    plt.figure(figsize=(10, 5))

    plt.bar(labels, values)

    plt.title("Business Analytics")

    plt.tight_layout()

    plt.savefig(f"charts/{filename}")

    plt.close()