import re
import math

# --- 1. Estruturas de Dados Obrigatórias ---

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Usada para as ocorrências (Postings List) na HashTable."""
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next: curr = curr.next
            curr.next = new_node
        self.size += 1

    def to_list(self):
        res = []
        curr = self.head
        while curr:
            res.append(curr.data)
            curr = curr.next
        return res

class HashTableChained:
    """Índice Invertido: Termo -> LinkedList de (doc_id, [posições])"""
    def __init__(self, capacity=101):
        self.capacity = capacity
        self.table = [None] * capacity
        self.count = 0

    def _hash(self, key):
        return hash(key) % self.capacity

    def put(self, key, doc_id, pos):
        idx = self._hash(key)
        if not self.table[idx]:
            self.table[idx] = [] # Encadeamento simples para a hash
        
        # Busca se o termo já existe na lista do balde
        found = False
        for entry in self.table[idx]:
            if entry[0] == key:
                # Se o termo existe, adiciona na postings list (LinkedList)
                postings = entry[1]
                # Verifica se o doc_id já está na lista para apenas adicionar a posição
                last_node = postings.head
                doc_found = False
                while last_node:
                    if last_node.data[0] == doc_id:
                        last_node.data[1].append(pos)
                        doc_found = True
                        break
                    last_node = last_node.next
                if not doc_found:
                    postings.append((doc_id, [pos]))
                found = True
                break
        
        if not found:
            new_postings = LinkedList()
            new_postings.append((doc_id, [pos]))
            self.table[idx].append([key, new_postings])
            self.count += 1

    def get(self, key):
        idx = self._hash(key)
        if self.table[idx]:
            for entry in self.table[idx]:
                if entry[0] == key:
                    return entry[1]
        return None

class BSTNode:
    def __init__(self, term):
        self.term = term
        self.left = None
        self.right = None

class BST:
    """BST para listagem ordenada e diagnóstico de termos."""
    def __init__(self):
        self.root = None

    def insert(self, term):
        self.root = self._insert(self.root, term)

    def _insert(self, node, term):
        if not node: return BSTNode(term)
        if term < node.term: node.left = self._insert(node.left, term)
        elif term > node.term: node.right = self._insert(node.right, term)
        return node

    def get_diagnostics(self):
        """BFS (Fila) para diagnóstico por níveis."""
        if not self.root: return []
        diagnostics = []
        queue = [(self.root, 0)]
        while queue:
            node, level = queue.pop(0)
            diagnostics.append((node.term, level))
            if node.left: queue.append((node.left, level + 1))
            if node.right: queue.append((node.right, level + 1))
        return diagnostics

# --- 2. Motor de Sugestão (Programação Dinâmica) ---

class SpellChecker:
    def __init__(self):
        self.memo = {}

    def distance(self, s1, s2):
        """Distância de Levenshtein com Memoization."""
        state = (s1, s2)
        if state in self.memo: return self.memo[state]
        
        if not s1: return len(s2)
        if not s2: return len(s1)
        
        if s1[0] == s2[0]:
            res = self.distance(s1[1:], s2[1:])
        else:
            res = 1 + min(
                self.distance(s1[1:], s2),    # Deletar
                self.distance(s1, s2[1:]),    # Inserir
                self.distance(s1[1:], s2[1:]) # Substituir
            )
        self.memo[state] = res
        return res

# --- 3. Motor de Busca e Processamento ---

class SearchEngine:
    def __init__(self, docs):
        self.index = HashTableChained()
        self.bst = BST()
        self.docs = docs
        self.spell = SpellChecker()
        self._build_index()

    def _tokenize(self, text):
        return re.findall(r'\w+', text.lower())

    def _build_index(self):
        for doc_id, text in enumerate(self.docs):
            tokens = self._tokenize(text)
            for pos, term in enumerate(tokens):
                self.index.put(term, doc_id, pos)
                self.bst.insert(term)

    def quicksort_results(self, results):
        """Ordenação dos resultados por score (descendente)."""
        if len(results) <= 1: return results
        pivot = results[len(results) // 2]
        left = [x for x in results if x['score'] > pivot['score']]
        middle = [x for x in results if x['score'] == pivot['score']]
        right = [x for x in results if x['score'] < pivot['score']]
        return self.quicksort_results(left) + middle + self.quicksort_results(right)

    def evaluate_query(self, query_str):
        """Parsing de consulta booleana (Simplificado para termos)."""
        # Exemplo simples de interseção (AND) para demonstração de lógica de consulta
        terms = self._tokenize(query_str)
        if not terms: return []
        
        # Pega resultados do primeiro termo
        res_list = self.index.get(terms[0])
        if not res_list:
            # Sugestão se o termo não existe
            return f"Termo '{terms[0]}' não encontrado. Você quis dizer: {self._get_suggestion(terms[0])}?"
            
        final_docs = {}
        curr = res_list.head
        while curr:
            doc_id, positions = curr.data
            score = len(positions) # Score simples: frequência
            final_docs[doc_id] = {'doc_id': doc_id, 'score': score, 'text': self.docs[doc_id]}
            curr = curr.next
            
        return self.quicksort_results(list(final_docs.values()))

    def _get_suggestion(self, term):
        all_terms = [t for t, lvl in self.bst.get_diagnostics()]
        best_term = None
        min_dist = float('inf')
        for t in all_terms:
            d = self.spell.distance(term, t)
            if d < min_dist:
                min_dist = d
                best_term = t
        return best_term

# --- Execução ---
documentos = [
    "Engenharia de software exige algoritmos eficientes.",
    "Estruturas de dados são a base da computação.",
    "O motor de busca usa indexação invertida e ordenação.",
    "Algoritmos de ordenação como QuickSort são rápidos."
]

engine = SearchEngine(documentos)

print("--- Diagnóstico da BST (BFS) ---")
for t, lvl in engine.bst.get_diagnostics()[:5]:
    print(f"Nível {lvl}: {t}")

print("\n--- Consulta: 'algoritmos' ---")
resultados = engine.evaluate_query("algoritmos")
for r in resultados:
    print(f"Doc {r['doc_id']} (Score {r['score']}): {r['text']}")

print("\n--- Sugestão de Termo Errado ('algoritmoo') ---")
print(engine.evaluate_query("algoritmoo"))