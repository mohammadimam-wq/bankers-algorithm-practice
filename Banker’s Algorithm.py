import numpy as np

allocation = np.array([
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
])

max_matrix = np.array([
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
])

available = np.array([3, 3, 2])

need = max_matrix - allocation

n_process = len(allocation)
finish = [False] * n_process
safe_sequence = []

work = available.copy()

print("Need Matrix:")
print(need)
print("\n--- Proses Eksekusi ---")

while len(safe_sequence) < n_process:
    found = False
    for i in range(n_process):
        if not finish[i] and all(need[i] <= work):
            print(f"P{i} dieksekusi, Need: {need[i]}, Available: {work}")
            work += allocation[i]
            finish[i] = True
            safe_sequence.append(f"P{i}")
            found = True

    if not found:
        break

print("\n--- Hasil ---")
if len(safe_sequence) == n_process:
    print("SISTEM AMAN (SAFE STATE)")
    print("Safe Sequence:", " -> ".join(safe_sequence))
else:
    print("SISTEM TIDAK AMAN (DEADLOCK)")