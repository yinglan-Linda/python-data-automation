from matplotlib import pyplot as plt

plt.rcParams["font.sans-serif"] = ["SimHei"]
# set font

# Rating Distribution
def generate_chart(data, title, xlabel):
    labels = [item["name"] for item in data]
    counts = [item["count"] for item in data]

    plt.figure(figsize=(8,5))

    plt.bar(labels, counts)

    plt.title(title)

    plt.xlabel(xlabel)

    plt.ylabel("Number of Books")

    filename = (
        title.lower()
        .replace(" ", "_")
        + ".png"
    )

    plt.savefig(filename)

    plt.close()