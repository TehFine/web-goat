import numpy as np
from collections import defaultdict

# =============================================
# Định nghĩa Mạng Bayes: Sprinkler Network
# =============================================

# Bảng CPT dưới dạng dictionary
# Key: (tên biến, giá trị cha), Value: P(biến = True | cha)

cpt = {
    'C': {(): 0.5},
    'S': {(True,): 0.1, (False,): 0.5},
    'R': {(True,): 0.8, (False,): 0.2},
    'W': {(True, True): 0.99,
          (True, False): 0.90,
          (False, True): 0.90,
          (False, False): 0.01}
}

# Cấu trúc cha của mỗi biến
parents = {
    'C': [],
    'S': ['C'],
    'R': ['C'],
    'W': ['S', 'R']
}

# Thứ tự topo
topo_order = ['C', 'S', 'R', 'W']


def get_prob(var, value, sample):
    """Lấy P(var = value | parents(var)) dựa trên mẫu hiện tại."""
    parent_vals = tuple(sample[p] for p in parents[var])
    p_true = cpt[var][parent_vals]
    return p_true if value else (1 - p_true)


def sample_from_cpt(var, sample):
    """Lấy mẫu ngẫu nhiên cho biến var."""
    parent_vals = tuple(sample[p] for p in parents[var])
    p_true = cpt[var][parent_vals]
    return np.random.random() < p_true


def weighted_sample(evidence):
    """
    Sinh một mẫu có trọng số.
    
    Returns:
        sample (dict): Gán giá trị cho tất cả biến
        weight (float): Trọng số của mẫu
    """
    sample = {}
    weight = 1.0
    
    for var in topo_order:
        if var in evidence:
            # Biến evidence: cố định giá trị, nhân vào weight
            e_val = evidence[var]
            sample[var] = e_val
            weight *= get_prob(var, e_val, sample)
        else:
            # Biến non-evidence: lấy mẫu ngẫu nhiên
            sample[var] = sample_from_cpt(var, sample)
    
    return sample, weight


def likelihood_weighting(query_var, evidence, n_samples=10000):
    """
    Ước lượng P(query_var | evidence) bằng Likelihood Weighting.
    
    Args:
        query_var: Biến cần query (str)
        evidence:  Dict {biến: giá trị}
        n_samples: Số mẫu
    
    Returns:
        Dict {True: P(Q=T|e), False: P(Q=F|e)}
    """
    weights = {True: 0.0, False: 0.0}
    
    for _ in range(n_samples):
        sample, w = weighted_sample(evidence)
        weights[sample[query_var]] += w
    
    total = sum(weights.values())
    return {v: w / total for v, w in weights.items()}


# =============================================
# Chạy thử nghiệm
# =============================================
np.random.seed(42)

# Query: P(R | W = True)
result = likelihood_weighting('R', evidence={'W': True}, n_samples=100000)

print("=" * 50)
print("Likelihood Weighting — Sprinkler Network")
print("=" * 50)
print(f"P(Rain = True  | WetGrass = True) ≈ {result[True]:.4f}")
print(f"P(Rain = False | WetGrass = True) ≈ {result[False]:.4f}")
print(f"\n(Giá trị exact ≈ 0.7079 và 0.2921)")

# So sánh số lượng mẫu
print("\n--- Ảnh hưởng của số mẫu ---")
for n in [100, 1000, 10000, 100000]:
    r = likelihood_weighting('R', evidence={'W': True}, n_samples=n)
    print(f"N={n:>7}: P(R=T|W=T) ≈ {r[True]:.4f}")

