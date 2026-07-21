import requests
import time
import matplotlib.pyplot as plt


def calculate_average(latencies):
    if not latencies:
        return 0
    return sum(latencies) / len(latencies)


def plot_latencies(latencies, title, label):
    x = list(range(1, len(latencies) + 1))

    plt.figure(figsize=(8, 4))
    plt.plot(x, latencies, marker="o", linestyle="-", label=label)
    plt.xlabel("Request number")
    plt.ylabel("Latency (ms)")
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("latency_plot.png")
    try:
        plt.show()
    except Exception:
        pass


url1 = "http://127.0.0.1:8000/stock/AAPL?q=" 
url2 = "http://127.0.0.1:8000/news/AAPL" 
num_requests = 50

latency_list_stock = []
latency_list_news = []

print(f"Sending {num_requests} requests to {url1}...")

for i in range(num_requests):
    start = time.time()
    response = requests.get(url1 + str(i)  )
    end = time.time()
    
    latency_ms = (end - start) * 1000
    latency_list_stock.append(latency_ms)
    print(f"Request {i+1}: {latency_ms:.2f} ms")

print("\nHere is your raw list of latencies for the stockes:")
print([round(lat, 2) for lat in latency_list_stock])
print(f"Average latency for stocks: {calculate_average(latency_list_stock):.2f} ms")

print(f"\nSending {num_requests} requests to {url2}...")

for i in range(num_requests):
    start = time.time()
    response = requests.get(url2)
    end = time.time()
    
    latency_ms = (end - start) * 1000
    latency_list_news.append(latency_ms)
    print(f"Request {i+1}: {latency_ms:.2f} ms")

print("\nHere is your raw list of latencies for the news:")
print([round(lat, 2) for lat in latency_list_news])
print(f"Average latency for news: {calculate_average(latency_list_news):.2f} ms")

plot_latencies(latency_list_stock, "Stock request latency", "Stock")
plot_latencies(latency_list_news, "News request latency", "News")

