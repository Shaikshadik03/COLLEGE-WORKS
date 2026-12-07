import random, time, os

os.system("color 0a")
steps = ["Scanning ports", "Bypassing firewall", "Cracking hash",
         "Injecting payload", "Downloading database"]

for s in steps:
    print(f"\n[*] {s}...")
    for i in range(0, 101, 5):
        bar = "#" * (i // 5) + "-" * (20 - i // 5)
        print(f"\r[{bar}] {i}%", end="", flush=True)
        time.sleep(random.uniform(0.02, 0.15))
    print()
    for _ in range(4):
        print("   " + " ".join(f"{random.randint(0, 255):02x}" for _ in range(16)))
        time.sleep(0.1)

print("\n*** ACCESS GRANTED ***")