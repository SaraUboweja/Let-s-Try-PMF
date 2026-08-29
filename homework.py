from math import comb
n = 10
p = 0.5
probability = sum(
    comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
    for k in range(2, 5)
)
print("Probability of getting between 2 and 4 heads:", probability)
