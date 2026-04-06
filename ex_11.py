class NoDuplo:
    """Nó para Lista Duplamente Encadeada (DLL)."""
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None
        self.anterior = None

class Deque:
    """
    Implementação de Deque (Double-Ended Queue) sobre uma DLL.
    Garante operações O(1) em ambas as extremidades.
    """
    def __init__(self):
        self.head = None
        self.tail = None
        self._tamanho = 0

    def esta_vazio(self):
        """Retorna True se o deque não possuir elementos."""
        return self._tamanho == 0

    def tamanho(self):
        """Retorna a quantidade atual de nós."""
        return self._tamanho

    # --- Operações de Inserção ---

    def insert_left(self, valor):
        """O(1): Insere no início (esquerda)."""
        novo = NoDuplo(valor)
        if self.esta_vazio():
            self.head = self.tail = novo
        else:
            novo.proximo = self.head
            self.head.anterior = novo
            self.head = novo
        self._tamanho += 1

    def insert_right(self, valor):
        """O(1): Insere no fim (direita)."""
        novo = NoDuplo(valor)
        if self.esta_vazio():
            self.head = self.tail = novo
        else:
            novo.anterior = self.tail
            self.tail.proximo = novo
            self.tail = novo
        self._tamanho += 1

    # --- Operações de Remoção ---

    def remove_left(self):
        """O(1): Remove e retorna o elemento da esquerda."""
        if self.esta_vazio():
            raise IndexError("Erro: Tentativa de remover de um Deque vazio.")
        
        valor = self.head.valor
        self.head = self.head.proximo
        
        if self.head:
            self.head.anterior = None
        else:
            self.tail = None  # Deque esvaziou
            
        self._tamanho -= 1
        return valor

    def remove_right(self):
        """O(1): Remove e retorna o elemento da direita."""
        if self.esta_vazio():
            raise IndexError("Erro: Tentativa de remover de um Deque vazio.")
            
        valor = self.tail.valor
        self.tail = self.tail.anterior
        
        if self.tail:
            self.tail.proximo = None
        else:
            self.head = None  # Deque esvaziou
            
        self._tamanho -= 1
        return valor

    # --- Operações de Observação (Peek) ---

    def peek_left(self):
        """O(1): Retorna o valor à esquerda sem remover."""
        if self.esta_vazio(): return None
        return self.head.valor

    def peek_right(self):
        """O(1): Retorna o valor à direita sem remover."""
        if self.esta_vazio(): return None
        return self.tail.valor

    # --- Validação de Invariantes ---

    def validar_integridade(self):
        """
        Verificação rigorosa das invariantes:
        1. Se vazio, head e tail devem ser None.
        2. O anterior do head deve ser None.
        3. O próximo do tail deve ser None.
        4. Encadeamento mútuo: A.proximo.anterior == A.
        5. Contagem física de nós deve bater com self._tamanho.
        """
        if self.esta_vazio():
            return self.head is None and self.tail is None
        
        if self.head.anterior is not None or self.tail.proximo is not None:
            return False
            
        contador = 0
        atual = self.head
        while atual:
            contador += 1
            if atual.proximo and atual.proximo.anterior != atual:
                return False
            if atual.proximo is None and atual != self.tail:
                return False
            atual = atual.proximo
            
        return contador == self._tamanho

# --- Bateria de Testes de Estresse ---

def executar_testes():
    dq = Deque()
    print("Iniciando bateria de testes rigorosos...")

    # Teste 1: Sequência alternada
    for i in range(100):
        if i % 2 == 0:
            dq.insert_right(f"R{i}")
        else:
            dq.insert_left(f"L{i}")
    
    assert dq.tamanho() == 100
    assert dq.validar_integridade()
    print("Teste 1 (Inserção 100 nós): OK")

    # Teste 2: Esvaziamento parcial e Peek
    assert dq.peek_left() == "L99"
    assert dq.peek_right() == "R98"
    
    for _ in range(50):
        dq.remove_left()
        dq.remove_right()
        
    assert dq.esta_vazio()
    assert dq.validar_integridade()
    print("Teste 2 (Remoção total e Invariantes): OK")

    # Teste 3: Operação em Deque unitário
    dq.insert_left("Único")
    assert dq.head == dq.tail
    dq.remove_right()
    assert dq.esta_vazio() and dq.validar_integridade()
    print("Teste 3 (Caso de borda: Nó único): OK")

    print("\nTodos os testes passaram com sucesso!")

if __name__ == "__main__":
    executar_testes()