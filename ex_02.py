import random

# --- 1. Algoritmos de Ordenação Instrumentados ---

def bubble_sort(arr):
    n = len(arr)
    comps, copies = 0, 0
    data = arr[:]
    for i in range(n):
        for j in range(0, n - i - 1):
            comps += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                copies += 3 # Troca = 3 cópias
    return data, comps, copies

def selection_sort(arr):
    n = len(arr)
    comps, copies = 0, 0
    data = arr[:]
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            if data[j] < data[min_idx]:
                min_idx = j
        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            copies += 3
    return data, comps, copies

def insertion_sort(arr):
    comps, copies = 0, 0
    data = arr[:]
    for i in range(1, len(data)):
        key = data[i]
        copies += 1 # Cópia da chave para variável temporária
        j = i - 1
        while j >= 0:
            comps += 1
            if data[j] > key:
                data[j + 1] = data[j]
                copies += 1
                j -= 1
            else:
                break
        data[j + 1] = key
        copies += 1
    return data, comps, copies

# --- 2. Estrutura BST para Validação ---

class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None

class BST:
    def __init__(self):
        self.root = None
        self.comps_insercao = 0

    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, root, key):
        if root is None:
            return Node(key)
        self.comps_insercao += 1
        if key < root.key:
            root.left = self._insert_recursive(root.left, key)
        else:
            root.right = self._insert_recursive(root.right, key)
        return root

    def in_order(self, root, res):
        if root:
            self.in_order(root.left, res)
            res.append(root.key)
            self.in_order(root.right, res)

# --- 3. Experimento e Coleta de Dados ---

def run_experiment():
    sizes = [100, 200, 400]
    patterns = ["Aleatório", "Ordenado", "Reverso", "Quase Ordenado"]
    
    for size in sizes:
        print(f"\n--- TAMANHO N = {size} ---")
        base = list(range(size))
        
        scenarios = {
            "Ordenado": base[:],
            "Reverso": base[::-1],
            "Aleatório": random.sample(range(size*10), size),
            "Quase Ordenado": base[:]
        }
        # Bagunça 5% do array para o "Quase Ordenado"
        for _ in range(int(size * 0.05)):
            i, j = random.sample(range(size), 2)
            scenarios["Quase Ordenado"][i], scenarios["Quase Ordenado"][j] = scenarios["Quase Ordenado"][j], scenarios["Quase Ordenado"][i]

        for name, arr in scenarios.items():
            _, b_c, b_k = bubble_sort(arr)
            _, s_c, s_k = selection_sort(arr)
            res_ins, i_c, i_k = insertion_sort(arr)
            
            # Validação via BST
            tree = BST()
            for x in arr: tree.insert(x)
            traversal = []
            tree.in_order(tree.root, traversal)
            is_valid = traversal == sorted(arr)
            
            print(f"[{name:^14}] Ins_Sort Comps: {i_c:<6} | Sel_Sort Copies: {s_k:<6} | BST Valid: {is_valid}")

run_experiment()
