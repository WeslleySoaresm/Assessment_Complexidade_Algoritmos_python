# --- 1. Estruturas de Base (Reutilizando Fila Circular) ---

class QueueFullError(Exception): pass
class QueueEmptyError(Exception): pass

class ArrayQueue:
    def __init__(self, capacity, name):
        self.capacity = capacity
        self.name = name
        self.items = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, item):
        if self.size == self.capacity:
            raise QueueFullError(f"Overflow na Fila {self.name}!")
        self.items[self.rear] = item
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise QueueEmptyError(f"Underflow na Fila {self.name}!")
        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item

# --- 2. Índice em Árvore Binária de Busca (BST) ---

class EventNode:
    def __init__(self, client_id, metadata):
        self.client_id = client_id # Ex: "A1"
        self.metadata = metadata
        self.left = self.right = None

class EventIndexBST:
    def __init__(self):
        self.root = None

    def insert(self, client_id, metadata):
        self.root = self._insert(self.root, client_id, metadata)

    def _insert(self, root, client_id, metadata):
        if root is None:
            return EventNode(client_id, metadata)
        if client_id < root.client_id:
            root.left = self._insert(root.left, client_id, metadata)
        else:
            root.right = self._insert(root.right, client_id, metadata)
        return root

    def in_order(self, root, results):
        if root:
            self.in_order(root.left, results)
            results.append((root.client_id, root.metadata))
            self.in_order(root.right, results)

# --- 3. Simulador de Eventos ---

class EventSimulator:
    def __init__(self):
        self.queues = {
            'a': ArrayQueue(5, 'A'), 'b': ArrayQueue(5, 'B'),
            'c': ArrayQueue(5, 'C'), 'd': ArrayQueue(5, 'D')
        }
        self.counters = {'a': 0, 'b': 0, 'c': 0, 'd': 0}
        self.index = EventIndexBST()
        self.log = []
        self.logic_time = 0

    def process_string(self, event_string):
        for char in event_string:
            self.logic_time += 1
            if char.islower(): # Chegada
                self._handle_arrival(char)
            elif char.isupper(): # Saída
                self._handle_departure(char)
            else: # Snapshot
                self._take_snapshot()

    def _handle_arrival(self, q_key):
        if q_key in self.queues:
            self.counters[q_key] += 1
            client_id = f"{q_key.upper()}{self.counters[q_key]}"
            try:
                self.queues[q_key].enqueue(client_id)
                self.log.append(f"T{self.logic_time}: {client_id} entrou na Fila {q_key.upper()}")
            except QueueFullError as e:
                self.log.append(f"T{self.logic_time}: ERRO - {e}")

    def _handle_departure(self, q_key):
        q_key_low = q_key.lower()
        if q_key_low in self.queues:
            try:
                client_id = self.queues[q_key_low].dequeue()
                metadata = {"time": self.logic_time, "status": "Atendido"}
                self.index.insert(client_id, metadata)
                self.log.append(f"T{self.logic_time}: {client_id} saiu (atendido)")
            except QueueEmptyError as e:
                self.log.append(f"T{self.logic_time}: ERRO - {e}")

    def _take_snapshot(self):
        print(f"\n--- Snapshot T{self.logic_time} ---")
        for k, q in self.queues.items():
            print(f"Fila {q.name}: {q.size} clientes")

# --- 4. Demonstração ---

def run():
    sim = EventSimulator()
    # a, b = chegada | A, B = saída | # = snapshot
    script = "aa b A # a B CC"
    print(f"Executando script: {script}")
    sim.process_string(script)
    
    print("\nLogs de Simulação:")
    for entry in sim.log: print(entry)
    
    print("\nÍndice BST (Listagem Ordenada por ID):")
    results = []
    sim.index.in_order(sim.index.root, results)
    for res in results: print(res)

run()