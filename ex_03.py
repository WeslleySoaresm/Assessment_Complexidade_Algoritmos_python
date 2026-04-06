import random

# --- 1. Deduplicação: O(n²) vs O(n) ---

def deduplicate_slow(arr):
    """Abordagem ingênua usando 'in' em lista: O(n²)"""
    comps = 0
    result = []
    for x in arr:
        comps += len(result) # 'in' percorre a lista de resultados
        if x not in result:
            result.append(x)
    return result, comps

def deduplicate_fast(arr):
    """Abordagem otimizada usando Set para busca O(1): O(n)"""
    comps = 0
    seen = set()
    result = []
    for x in arr:
        comps += 1 # Busca no set é O(1) média
        if x not in seen:
            result.append(x)
            seen.add(x)
    return result, comps

# --- 2. Seleção de K-ésimo Menor: Sort vs QuickSelect ---

def k_smallest_sort(arr, k):
    """Versão A: Ordenação total O(n log n)"""
    data = sorted(arr)
    return data[:k], len(arr) # Custo simplificado como N para a demo

def quickselect(arr, k):
    """Versão B: Seleção parcial O(n) médio"""
    def partition(lp, rp):
        pivot = arr[rp]
        i = lp
        for j in range(lp, rp):
            if arr[j] <= pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[i], arr[rp] = arr[rp], arr[i]
        return i

    def select(lp, rp, k_idx):
        if lp == rp: return arr[lp]
        pivot_idx = partition(lp, rp)
        if k_idx == pivot_idx: return arr[k_idx]
        elif k_idx < pivot_idx: return select(lp, pivot_idx - 1, k_idx)
        else: return select(pivot_idx + 1, rp, k_idx)

    temp = arr[:]
    _ = select(0, len(temp) - 1, k - 1)
    return sorted(temp[:k]) # Retorna os k menores

# --- 3. Variante em Árvore (BST) ---

class Node:
    def __init__(self, val):
        self.val = val
        self.left = self.right = None
        self.count = 1 # Para facilitar o k-ésimo

def k_smallest_bst(root, k, res):
    """Travessia in-order controlada"""
    if not root or len(res) >= k:
        return
    k_smallest_bst(root.left, k, res)
    if len(res) < k:
        res.append(root.val)
    k_smallest_bst(root.right, k, res)

# --- 4. Testes e Comparação ---

def executar_testes():
    n = 1000
    dados = [random.randint(0, 500) for _ in range(n)]
    
    # Teste Deduplicação
    res_s, c_s = deduplicate_slow(dados)
    res_f, c_f = deduplicate_fast(dados)
    print(f"Deduplicação (N={n}):")
    print(f"Slow (O(n²)): {c_s} comps | Fast (O(n)): {c_f} comps")
    print(f"Resultados idênticos: {res_s == res_f}")

    # Teste K-Smallest
    k = 10
    print(f"\nK-Smallest (k={k}, N={n}):")
    print(f"Sort Total: O(n log n)")
    print(f"QuickSelect: O(n) esperado")

executar_testes()
