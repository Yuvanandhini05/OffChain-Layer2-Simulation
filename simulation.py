import time
import random

# -------------------------------
# Simple Blockchain Simulation
# -------------------------------
class Blockchain:
    def __init__(self):
        self.chain = []
        self.cost = 0

    def add_transaction(self, sender, receiver, amount):
        time.sleep(0.5)  # simulate slow blockchain
        self.chain.append((sender, receiver, amount))
        self.cost += 1  # each tx costs 1 unit

# -------------------------------
# Lightning Network Simulation
# -------------------------------
class LightningChannel:
    def __init__(self, user1, user2, balance1, balance2):
        self.user1 = user1
        self.user2 = user2
        self.balance1 = balance1
        self.balance2 = balance2
        self.tx_count = 0

    def send(self, sender, amount):
        if sender == self.user1 and self.balance1 >= amount:
            self.balance1 -= amount
            self.balance2 += amount
            self.tx_count += 1
        elif sender == self.user2 and self.balance2 >= amount:
            self.balance2 -= amount
            self.balance1 += amount
            self.tx_count += 1

# -------------------------------
# Rollup Simulation
# -------------------------------
class Rollup:
    def __init__(self):
        self.batch = []
        self.onchain_cost = 0

    def add_transaction(self, sender, receiver, amount):
        self.batch.append((sender, receiver, amount))

    def submit_batch(self):
        time.sleep(1)  # simulate batch processing
        self.onchain_cost += 1  # only 1 on-chain tx for whole batch
        self.batch.clear()

# -------------------------------
# Main Simulation
# -------------------------------
print("=== Off-Chain Transaction Simulation ===")

users = ["Alice", "Bob", "Charlie"]

# On-chain test
blockchain = Blockchain()
start = time.time()
for i in range(5):
    blockchain.add_transaction("Alice", "Bob", random.randint(1, 10))
end = time.time()

print("\n--- On-Chain ---")
print("Transactions:", len(blockchain.chain))
print("Time Taken:", round(end - start, 2), "seconds")
print("Cost:", blockchain.cost)

# Lightning test
channel = LightningChannel("Alice", "Bob", 100, 100)
start = time.time()
for i in range(20):
    channel.send("Alice", random.randint(1, 5))
end = time.time()

print("\n--- Lightning (Off-Chain) ---")
print("Off-chain Transactions:", channel.tx_count)
print("Time Taken:", round(end - start, 2), "seconds")
print("On-chain Cost: 2 (open + close channel)")

# Rollup test
rollup = Rollup()
start = time.time()
for i in range(20):
    rollup.add_transaction("Alice", "Charlie", random.randint(1, 10))
rollup.submit_batch()
end = time.time()

print("\n--- Rollup ---")
print("Transactions in batch: 20")
print("Time Taken:", round(end - start, 2), "seconds")
print("On-chain Cost:", rollup.onchain_cost)

print("\n=== Simulation Complete ===")
