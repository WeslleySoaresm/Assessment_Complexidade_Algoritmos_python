import random

# --- 1. Estrutura de Nó para a Lista Encadeada do Bucket ---

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

# --- 2. Implementação da HashTable com Encadeamento ---

class HashTableChained:
    def __init__(self, initial_capacity=8):
        self.capacity = initial_capacity
        self.size = 0
        self.buckets = [None] * self.capacity
        self.load_factor_threshold = 0.75
        self.total_comps = 0 # Instrumentação

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        # Verifica redimensionamento (Rehash)
        if self.size / self.capacity >= self.load_factor_threshold:
            self._resize()

        index = self._hash(key)
        if self.buckets[index] is None:
            self.buckets[index] = Node(key, value)
            self.size += 1
        else:
            curr = self.buckets[index]
            while True:
                self.total_comps += 1
                if curr.key == key:
                    curr.value = value # Atualiza se já existir
                    return
                if curr.next is None: break
                curr = curr.next
            
            # Insere no fim da lista do bucket
            new_node = Node(key, value)
            curr.next = new_node
            self.size += 1

    def get(self, key):
        index = self._hash(key)
        curr = self.buckets[index]
        while curr:
            self.total_comps += 1
            if curr.key == key:
                return curr.value
            curr = curr.next
        return None

    def _resize(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [None] * self.capacity
        self.size = 0
        
        for head in old_buckets:
            curr = head
            while curr:
                self.put(curr.key, curr.value)
                curr = curr.next

    def __len__(self):
        return self.size

# --- 3. Testes e Cenário Adversarial ---

def test_hashtable():
    ht = HashTableChained(4)
    
    # Inserção Normal
    for i in range(10):
        ht.put(f"key_{i}", i)
    
    print(f"Tamanho após inserções: {len(ht)}")
    print(f"Capacidade atual (após rehash): {ht.capacity}")

    # Cenário Adversarial: Chaves que colidem (mesmo hash proposital)
    class BadHashKey:
        def __init__(self, val): self.val = val
        def __hash__(self): return 42 # Colisão forçada
        def __eq__(self, other): return self.val == other.val

    bad_ht = HashTableChained(10)
    for i in range(5):
        bad_ht.put(BadHashKey(i), i)
    
    print(f"\nCenário Adversarial (Colisões forçadas):")
    print(f"Comparações para buscar na lista encadeada: {bad_ht.total_comps}")

test_hashtable()