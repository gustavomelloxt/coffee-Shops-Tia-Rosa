class Produto:
    def __init__(self, codigo, nome, preco):
        self.codigo = codigo
        self.nome = nome
        self.preco = preco
    def __str__(self):
        return f"{self.codigo} - {self.nome} (R${self.preco:.2f})"

class Cliente:
    def __init__(self, id_cliente, nome, telefone):
        self.id_cliente = id_cliente
        self.nome = nome
        self.telefone = telefone
    def __str__(self):
        return f"{self.id_cliente} - {self.nome} ({self.telefone})"

class Pedido:
    def __init__(self, cliente, produtos):
        self.cliente = cliente
        self.produtos = produtos
    def total(self):
        return sum(produto.preco for produto in self.produtos)
    def __str__(self):
        lista_produtos = "\n".join([f"- {p.nome} (R${p.preco:.2f})" for p in self.produtos])
        return f"Pedido de {self.cliente.nome}:\n{lista_produtos}\nTotal: R${self.total():.2f}"

produtos = []
clientes = []
pedidos = []

def cadastrar_produto():
    codigo = input("Código do produto: ")
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    produtos.append(Produto(codigo, nome, preco))
    print("✅ Produto cadastrado com sucesso!\n")

def listar_produtos():
    if not produtos:
        print("⚠️ Nenhum produto cadastrado.\n")
    else:
        print("\n=== Lista de Produtos ===")
        for p in produtos:
            print(p)
        print()

def cadastrar_cliente():
    id_cliente = input("ID do cliente: ")
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")
    clientes.append(Cliente(id_cliente, nome, telefone))
    print("✅ Cliente cadastrado com sucesso!\n")

def listar_clientes():
    if not clientes:
        print("⚠️ Nenhum cliente cadastrado.\n")
    else:
        print("\n=== Lista de Clientes ===")
        for c in clientes:
            print(c)
        print()

def registrar_pedido():
    if not clientes or not produtos:
        print("⚠️ Cadastre clientes e produtos antes de registrar um pedido.\n")
        return
    listar_clientes()
    id_cliente = input("Digite o ID do cliente: ")
    cliente = next((c for c in clientes if c.id_cliente == id_cliente), None)
    if not cliente:
        print("❌ Cliente não encontrado.\n")
        return
    listar_produtos()
    codigos = input("Digite os códigos dos produtos (separados por vírgula): ").split(",")
    lista_produtos = [p for p in produtos if p.codigo in codigos]
    if not lista_produtos:
        print("❌ Nenhum produto válido selecionado.\n")
        return
    pedido = Pedido(cliente, lista_produtos)
    pedidos.append(pedido)
    print("✅ Pedido registrado com sucesso!")
    print(pedido)
    print()

def listar_pedidos():
    if not pedidos:
        print("⚠️ Nenhum pedido registrado.\n")
    else:
        print("\n=== Lista de Pedidos ===")
        for p in pedidos:
            print(p)
            print("--------------------")

def menu():
    while True:
        print("=== Coffee Shops Tia Rosa ===")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Cadastrar Cliente")
        print("4. Listar Clientes")
        print("5. Registrar Pedido")
        print("6. Listar Pedidos")
        print("0. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            cadastrar_cliente()
        elif opcao == "4":
            listar_clientes()
        elif opcao == "5":
            registrar_pedido()
        elif opcao == "6":
            listar_pedidos()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

if __name__ == "__main__":
    menu()
