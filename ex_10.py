import random
import time

# --- 1. Utilitários de Instrumentação ---

class Metrics:
    def __init__(self):
        self.comps = 0
        self.moves = 0

    def reset(self):
        self.comps = 0
        self.moves = 0

# --- 2. Algoritmos de Ordenação e Seleção ---

def insertion_sort(arr, low, high, metrics):
    for i in range(low + 1, high + 1):
        key = arr[i]
        j = i - 1
        while j >= low:
            metrics.comps += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                metrics.moves += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
        metrics.moves += 1

def quicksort(arr, low, high, short_threshold, metrics):
    if low < high:
        if (high - low) <= short_threshold:
            insertion_sort(arr, low, high, metrics)
            return

        pivot_idx = partition(arr, low, high, metrics)
        quicksort(arr, low, pivot_idx - 1, short_threshold, metrics)
        quicksort(arr, pivot_idx + 1, high, short_threshold, metrics)

def partition(arr, low, high, metrics):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        metrics.comps += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            metrics.moves += 2
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    metrics.moves += 2
    return i + 1

def quickselect(arr, low, high, k, metrics):
    if low == high:
        return arr[low]
    
    pivot_idx = partition(arr, low, high, metrics)
    
    if k == pivot_idx:
        return arr[k]
    elif k < pivot_idx:
        return quickselect(arr, low, pivot_idx - 1, k, metrics)
    else:
        return quickselect(arr, pivot_idx + 1, high, k, metrics)

# --- 3. Implementação Completa de Lista Encadeada (Exercício 10) ---

class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None  # Decisão de design: ponteiro para cauda para insert_last O(1)
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self.head is None

    def insert_first(self, value):
        """Custo: O(1)"""
        new_node = Node(value)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self._size += 1

    def insert_last(self, value):
        """Custo: O(1) devido ao ponteiro self.tail"""
        new_node = Node(value)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def insert_at(self, index, value):
        """Custo: O(n) no pior caso (inserção no final sem tail ou meio)"""
        if index < 0 or index > self._size:
            raise IndexError("Índice fora dos limites da lista.")
        
        if index == 0:
            self.insert_first(value)
        elif index == self._size:
            self.insert_last(value)
        else:
            new_node = Node(value)
            curr = self.head
            for _ in range(index - 1):
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node
            self._size += 1

    def search(self, value):
        """Custo: O(n) - Busca Linear"""
        curr = self.head
        idx = 0
        while curr:
            if curr.val == value:
                return idx
            curr = curr.next
            idx += 1
        return -1

    def delete_at(self, index):
        """Custo: O(n)"""
        if index < 0 or index >= self._size:
            raise IndexError("Erro ao deletar: Índice inválido.")
        
        if index == 0:
            val = self.head.val
            self.head = self.head.next
            if self.head is None:
                self.tail = None
        else:
            curr = self.head
            for _ in range(index - 1):
                curr = curr.next
            val = curr.next.val
            curr.next = curr.next.next
            if index == self._size - 1:
                self.tail = curr
        
        self._size -= 1
        return val

    def __str__(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.val))
            curr = curr.next
        return "[" + " -> ".join(elements) + "]"

# --- 4. Demonstração e Análise de Eficiência ---

def partition_linked_list(head):
    """Particiona a lista em Menores, Iguais e Maiores (estável)"""
    if not head or not head.next:
        return head, head, head

    pivot = head
    smaller_head = smaller_tail = None
    equal_head = equal_tail = pivot
    greater_head = greater_tail = None
    
    curr = head.next
    while curr:
        if curr.val < pivot.val:
            if not smaller_head: smaller_head = smaller_tail = curr
            else:
                smaller_tail.next = curr
                smaller_tail = curr
        elif curr.val == pivot.val:
            equal_tail.next = curr
            equal_tail = curr
        else:
            if not greater_head: greater_head = greater_tail = curr
            else:
                greater_tail.next = curr
                greater_tail = curr
        curr = curr.next

    if smaller_tail: smaller_tail.next = None
    equal_tail.next = None
    if greater_tail: greater_tail.next = None
    
    return smaller_head, equal_head, greater_head

def run_benchmarks():
    # 1. Benchmark QuickSort/Select
    size = 100
    data = [random.randint(0, 1000) for _ in range(size)]
    m = Metrics()

    print(f"--- Benchmark QuickSort (N={size}) ---")
    for threshold in [0, 10, 20]:
        temp = data[:]
        m.reset()
        quicksort(temp, 0, len(temp)-1, threshold, m)
        print(f"Threshold {threshold}: {m.comps} comparações, {m.moves} movimentações")

    # 2. Testes da SinglyLinkedList (Exercício 10)
    print(f"\n--- Testes SinglyLinkedList ---")
    ll = SinglyLinkedList()
    ll.insert_first(10)
    ll.insert_last(30)
    ll.insert_at(1, 20)
    print(f"Lista após inserções: {ll}")
    print(f"Tamanho da lista: {len(ll)}")
    
    # Experimento de busca linear
    target = 30
    start_time = time.perf_counter()
    pos = ll.search(target)
    end_time = time.perf_counter()
    print(f"Busca pelo valor {target}: Posição {pos} (Tempo: {end_time - start_time:.8f}s)")

    ll.delete_at(1)
    print(f"Lista após deletar índice 1: {ll}")

if __name__ == "__main__":
    run_benchmarks()