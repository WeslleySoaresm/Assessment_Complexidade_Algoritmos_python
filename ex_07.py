# --- 1. Lista Encadeada para Gerenciamento de Caminho (Stack) ---

class PathNode:
    def __init__(self, name):
        self.name = name
        self.next = None

class PathStack:
    """Implementação de Pilha por Lista Encadeada para rastrear o caminho atual"""
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, name):
        new_node = PathNode(name)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def pop(self):
        if not self.head: return None
        name = self.head.name
        self.head = self.head.next
        self.size -= 1
        return name

    def to_string(self):
        names = []
        curr = self.head
        while curr:
            names.append(curr.name)
            curr = curr.next
        return "/" + "/".join(reversed(names))

# --- 2. Estrutura da Árvore de Diretórios ---

class FSNode:
    def __init__(self, name, is_directory=True):
        self.name = name
        self.is_directory = is_directory
        self.children = {} # Dicionário para busca O(1) de filhos por nome

class DirectoryTree:
    def __init__(self):
        self.root = FSNode("root")

    def insert(self, path, is_dir=True):
        """Insere um nó no caminho especificado (ex: 'root/docs/file.txt')"""
        parts = path.strip("/").split("/")
        curr = self.root
        
        # Ignora o primeiro se for 'root'
        start_idx = 1 if parts[0] == "root" else 0
        
        for i in range(start_idx, len(parts)):
            name = parts[i]
            if name not in curr.children:
                # Se for o último elemento do path, respeita o is_dir
                new_is_dir = is_dir if i == len(parts) - 1 else True
                curr.children[name] = FSNode(name, new_is_dir)
            curr = curr.children[name]

    def walk(self, node=None, path_stack=None, results=None):
        """Travessia recursiva em Pré-Ordem para listar caminhos"""
        if node is None:
            node = self.root
            path_stack = PathStack()
            results = []

        path_stack.push(node.name)
        current_path = path_stack.to_string()
        results.append(current_path)

        # Recursão para filhos (ordenados por nome para consistência)
        for child_name in sorted(node.children.keys()):
            self.walk(node.children[child_name], path_stack, results)

        path_stack.pop() # Backtracking
        return results

    def delete(self, path):
        """Deleção recursiva (Política: Deleção em Cascata)"""
        parts = path.strip("/").split("/")
        if len(parts) <= 1: return # Não deleta a raiz
        
        def _delete_recursive(parent, target_name_idx):
            name = parts[target_name_idx]
            if name not in parent.children:
                return False
            
            if target_name_idx == len(parts) - 1:
                # Alvo encontrado: remove e todos os seus filhos (cascata)
                del parent.children[name]
                return True
            
            return _delete_recursive(parent.children[name], target_name_idx + 1)

        _delete_recursive(self.root, 1 if parts[0] == "root" else 0)

# --- 3. Demonstração e Testes ---

def run_fs_demo():
    fs = DirectoryTree()
    
    # Criando estrutura
    fs.insert("root/users/bin")
    fs.insert("root/users/docs/trabalho.pdf", is_dir=False)
    fs.insert("root/system/logs/error.log", is_dir=False)
    
    print("Estrutura Completa (Walk Recursivo):")
    paths = fs.walk()
    for p in paths: print(p)
    
    print("\nDeletando 'root/users/docs' (Cascata)...")
    fs.delete("root/users/docs")
    
    print("\nEstrutura Pós-Deleção:")
    for p in fs.walk(): print(p)

run_fs_demo()