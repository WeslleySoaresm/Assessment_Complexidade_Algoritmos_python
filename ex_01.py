import random
import time

# --- 1. Implementação das Buscas Instrumentadas ---

def linear_search(arr, target):
    """Busca linear contando comparações."""
    comparacoes = 0
    for i in range(len(arr)):
        comparacoes += 1
        if arr[i] == target:
            return i, comparacoes
    return -1, comparacoes

def binary_search(arr, target):
    """Busca binária com verificação de pré-condição e contagem."""
    comparacoes = 0
    
    # Estratégia de "Falha Rápida" (Quick Check)
    # Custo O(1): Verificamos apenas se o primeiro é menor que o último.
    # Risco de Falso Positivo: Um array como [1, 10, 2, 20] passaria, 
    # mas falharia na lógica da busca binária depois. É um trade-off de performance.
    if len(arr) > 1 and arr[0] > arr[-1]:
        return -2, 0  # Erro de ordenação detectado rapidamente
    
    baixo = 0
    alto = len(arr) - 1
    
    while baixo <= alto:
        comparacoes += 1
        meio = (baixo + alto) // 2
        if arr[meio] == target:
            return meio, comparacoes
        elif arr[meio] < target:
            baixo = meio + 1
        else:
            alto = meio - 1
            
    return -1, comparacoes

# --- 2. Singly Linked List ---

class No:
    def __init__(self, value):
        self.value = value
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0
    
    def append(self, value):
        novo_no = No(value)
        if not self.head:
            self.head = novo_no
        else:
            atual = self.head
            while atual.next:
                atual = atual.next
            atual.next = novo_no
        self.size += 1

    def search(self, target):
        """Busca linear em lista encadeada."""
        comparacoes = 0
        atual = self.head
        index = 0
        while atual:
            comparacoes += 1
            if atual.value == target:
                return index, comparacoes
            atual = atual.next
            index += 1
        return -1, comparacoes

# --- 3. Gerador de Vetores e Testes em Escala ---

def gerar_cenarios(n):
    ordenado = list(range(n))
    reverso = ordenado[::-1]
    aleatorio = random.sample(range(n * 10), n)
    return ordenado, reverso, aleatorio

escalas = [100, 500, 1000, 5000, 10000]
print(f"{'N':>6} | {'Busca Linear (Comp)':>20} | {'Busca Binária (Comp)':>20}")
print("-" * 55)

for n in escalas:
    ordenado, reverso, aleatorio = gerar_cenarios(n)
    alvo = -1 # Pior caso (elemento não existe) para medir custo máximo
    
    _, comp_linear = linear_search(ordenado, alvo)
    _, comp_binaria = binary_search(ordenado, alvo)
    
    print(f"{n:>6} | {comp_linear:>20} | {comp_binaria:>20}")

# --- 4. Comparação Array vs Lista Encadeada ---
print("\nComparação: Array vs Lista Encadeada (N=1000)")
n_comp = 1000
dados = list(range(n_comp))
lista_encadeada = SinglyLinkedList()
for d in dados: lista_encadeada.append(d)

_, c_array = linear_search(dados, 999)
_, c_lista = lista_encadeada.search(999)

print(f"Comparações Array: {c_array}")
print(f"Comparações Lista: {c_lista}")
