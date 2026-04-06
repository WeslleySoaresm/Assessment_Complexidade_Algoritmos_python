# --- 1. Estruturas Lineares com Capacidade Fixa ---

class StackOverflowError(Exception): pass
class StackUnderflowError(Exception): pass
class QueueFullError(Exception): pass
class QueueEmptyError(Exception): pass

class ArrayStack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.top = -1

    def push(self, item):
        if self.top == self.capacity - 1:
            raise StackOverflowError("Pilha cheia!")
        self.top += 1
        self.items[self.top] = item

    def pop(self):
        if self.is_empty():
            raise StackUnderflowError("Pilha vazia!")
        item = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return item

    def is_empty(self):
        return self.top == -1

class ArrayQueue:
    """Fila Circular com Wraparound"""
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, item):
        if self.size == self.capacity:
            raise QueueFullError("Fila cheia!")
        self.items[self.rear] = item
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise QueueEmptyError("Fila vazia!")
        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item

# --- 2. Árvore de Expressão ---

class ExpressionNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_expression_tree(postfix_expression):
    stack = ArrayStack(len(postfix_expression))
    operators = {'+', '-', '*', '/'}
    
    tokens = postfix_expression.split()
    
    for token in tokens:
        if token not in operators:
            # Operando: cria nó e empilha
            stack.push(ExpressionNode(token))
        else:
            # Operador: retira dois operandos e combina
            try:
                right = stack.pop()
                left = stack.pop()
                node = ExpressionNode(token)
                node.left = left
                node.right = right
                stack.push(node)
            except StackUnderflowError:
                raise ValueError("Expressão Inválida: Operadores sem operandos suficientes.")
                
    root = stack.pop()
    if not stack.is_empty():
        raise ValueError("Expressão Inválida: Sobra de operandos.")
    return root

def evaluate_tree(node):
    """Avaliação por travessia pós-ordem (recursiva)"""
    if node.left is None and node.right is None:
        return float(node.value)
    
    left_val = evaluate_tree(node.left)
    right_val = evaluate_tree(node.right)
    
    if node.value == '+': return left_val + right_val
    if node.value == '-': return left_val - right_val
    if node.value == '*': return left_val * right_val
    if node.value == '/': return left_val / right_val

# --- 3. Execução e Demonstração ---

def demonstrar():
    # Exemplo: (3 + 5) * 2 -> "3 5 + 2 *"
    exp = "3 5 + 2 *"
    print(f"Expressão Pós-fixa: {exp}")
    
    try:
        root = build_expression_tree(exp)
        resultado = evaluate_tree(root)
        print(f"Resultado da Árvore: {resultado}")
    except Exception as e:
        print(f"Erro: {e}")

demonstrar()