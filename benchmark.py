import hashlib
import time
import client
import matplotlib.pyplot as plt

HASH_FUNCTIONS = {
    "SHA-256":   hashlib.sha256,
    "SHA3-256":  hashlib.sha3_256,
    "BLAKE2s":   lambda data: hashlib.blake2s(data),
}

def benchmark_hash(name, hash_fn, password, iterations=10000):
    print(f"\n[BENCHMARK] Testing {name} over {iterations} iterations...")
    
    start = time.time()
    for _ in range(iterations):
        client.hash_password(password, hash_fn, verbose=False)
    end = time.time()
    
    elapsed = end - start
    print(f"[BENCHMARK] {name} → {elapsed:.4f} seconds")
    return elapsed
def plot_results(results):
    names  = list(results.keys())
    times  = list(results.values())
    colors = ["#3498db", "#e74c3c", "#2ecc71"]

    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, times, color=colors, width=0.4)

    # add time labels on top of each bar
    for bar, t in zip(bars, times):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.0005,
            f"{t:.4f}s",
            ha="center",
            fontsize=10
        )

    plt.title("Hash Function Performance Comparison\n(10,000 iterations)", fontsize=13)
    plt.xlabel("Hash Function")
    plt.ylabel("Time (seconds)")
    plt.tight_layout()
    plt.savefig("benchmark_results.png", dpi=150)
    plt.show()
    print("[BENCHMARK] Graph saved as benchmark_results.png")

if __name__ == "__main__":
    PASSWORD = "mypassword123"
    results = {}

    for name, hash_fn in HASH_FUNCTIONS.items():
        results[name] = benchmark_hash(name, hash_fn, PASSWORD)

    print("\n========== BENCHMARK RESULTS ==========")
    print(f"{'Hash Function':<12} {'Time (s)':>10}")
    print("-" * 24)
    for name, elapsed in results.items():
        print(f"{name:<12} {elapsed:>10.4f}s")
    
    best = min(results, key=results.get)
    print(f"\n[RESULT] Fastest: {best}")
    plot_results(results)