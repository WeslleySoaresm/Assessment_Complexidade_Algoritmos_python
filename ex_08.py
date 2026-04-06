import sys

# --- 1. HashTable para Memoization (Baseada no Exercício 4) ---

class MemoTable:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.hits = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, value)
                return
        self.buckets[idx].append((key, value))

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                self.hits += 1
                return v
        return None

# --- 2. Estrutura da Árvore de Subproblemas ---

class SubproblemNode:
    def __init__(self, state):
        self.state = state  # O valor 'amount' restante
        self.children = []

# --- 3. Solução com Programação Dinâmica ---

class CoinSolver:
    def __init__(self, coins):
        self.coins = coins
        self.calls = 0
        self.memo = MemoTable()
        self.root = None

    def solve_recursive(self, amount, parent_node=None):
        """Versão recursiva pura com construção de árvore"""
        self.calls += 1
        current_node = SubproblemNode(amount)
        if parent_node:
            parent_node.children.append(current_node)
        else:
            self.root = current_node

        if amount == 0: return 0
        if amount < 0: return float('inf')

        res = float('inf')
        for coin in self.coins:
            sub_res = self.solve_recursive(amount - coin, current_node)
            if sub_res != float('inf'):
                res = min(res, 1 + sub_res)
        return res

    def solve_memo(self, amount, parent_node=None):
        """Versão com Memoization"""
        self.calls += 1
        
        # Check Memo
        cached = self.memo.get(amount)
        if cached is not None: return cached

        current_node = SubproblemNode(amount)
        if parent_node: parent_node.children.append(current_node)

        if amount == 0: return 0
        if amount < 0: return float('inf')

        res = float('inf')
        for coin in self.coins:
            sub_res = self.solve_memo(amount - coin, current_node)
            if sub_res != float('inf'):
                res = min(res, 1 + sub_res)
        
        self.memo.put(amount, res)
        return res

# --- 4. Demonstração e Comparação ---

def run_dp_demo():
    moedas = [1, 2, 5]
    valor = 15
    
    print(f"--- Problema: Troco para {valor} com moedas {moedas} ---")
    
    # Teste Recursivo Puro
    solver_puro = CoinSolver(moedas)
    res_puro = solver_puro.solve_recursive(valor)
    print(f"Recursivo Puro -> Resultado: {res_puro} | Chamadas: {solver_puro.calls}")
    
    # Teste com Memoization
    solver_memo = CoinSolver(moedas)
    res_memo = solver_memo.solve_memo(valor)
    print(f"Com Memoization -> Resultado: {res_memo} | Chamadas: {solver_memo.calls} | Cache Hits: {solver_memo.memo.hits}")

    print("\n[Nota]: Repare na redução drástica de chamadas recursivas.")

run_dp_demo()