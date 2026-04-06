import random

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
        # Otimização: usa Insertion Sort para subarrays pequenos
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

# --- 3. Variante em Lista Encadeada ---

class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def partition_linked_list(head):
    """Particiona a lista em Menores, Iguais e Maiores que o pivô (estável)"""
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

    # Finaliza as sublistas
    if smaller_tail: smaller_tail.next = None
    equal_tail.next = None
    if greater_tail: greater_tail.next = None
    
    return smaller_head, equal_head, greater_head

# --- 4. Demonstração e Análise ---

def run_benchmarks():
    size = 100
    data = [random.randint(0, 1000) for _ in range(size)]
    m = Metrics()

    print(f"--- Benchmark QuickSort (N={size}) ---")
    for threshold in [0, 10, 20]:
        temp = data[:]
        m.reset()
        quicksort(temp, 0, len(temp)-1, threshold, m)
        print(f"Threshold {threshold}: {m.comps} comparações, {m.moves} movimentações")

    print(f"\n--- Benchmark QuickSelect (K-ésimo menor) ---")
    m.reset()
    k_idx = 10
    val = quickselect(data[:], 0, size-1, k_idx, m)
    print(f"Valor no índice {k_idx}: {val} | Custo: {m.comps} comps")

run_benchmarks()