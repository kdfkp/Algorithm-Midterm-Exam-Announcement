import math

A = (1, 1)
B = (4, 4)
C = (6, 1)
P = (3, 2)

def l1(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])

def l2(p, q):
    return math.sqrt((p[0] - q[0])**2 + (p[1] - q[1])**2)

print("L1 distances:")
print("A:", l1(P, A))
print("B:", l1(P, B))
print("C:", l1(P, C))

print("L2 distances:")
print("A:", round(l2(P, A), 3))
print("B:", round(l2(P, B), 3))
print("C:", round(l2(P, C), 3))

# ...existing code...
# Nearest-neighbor determination with tie-break: choose first encountered minimum (A, then B, then C)
labels = ['A', 'B', 'C']
points = {'A': A, 'B': B, 'C': C}

l1_dists = {lbl: l1(P, points[lbl]) for lbl in labels}
l2_dists = {lbl: l2(P, points[lbl]) for lbl in labels}

# L1 nearest (first-occurrence tie-break)
min_l1 = min(l1_dists.values())
nearest_l1 = next(lbl for lbl in labels if l1_dists[lbl] == min_l1)

# L2 nearest (use isclose for floating comparison)
min_l2 = min(l2_dists.values())
nearest_l2 = next(lbl for lbl in labels if math.isclose(l2_dists[lbl], min_l2, rel_tol=1e-9))

print()
print("Nearest neighbor:")
print(f"L1: {nearest_l1} (distance {l1_dists[nearest_l1]})")
print(f"L2: {nearest_l2} (distance {round(l2_dists[nearest_l2], 3)})")

if nearest_l1 == nearest_l2:
    print(f"Nearest under both L1 and L2: {nearest_l1}")
else:
    print(f"Different nearest: L1 -> {nearest_l1}, L2 -> {nearest_l2}")