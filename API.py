from datetime import datetime
import json
import uuid

def gerar_id():
    return str(uuid.uuid4())

class Pessoa:
    def __init__(self, nome, email):
        self.id = gerar_id()
        self.nome = nome
        self.email = email

class Funcionario (Pessoa):
    def __init__(self, nome, email, cargo, salario):
        super().__init__(nome, email)
        self.cargo = cargo
        self.salario = salario
        self.ativo = True

class Cliente(Pessoa):
    def __init__(self, nome, email):
        super().__init__(nome, email)
        self.data_cadastro = datetime.now()

class Produto:
    def __init__(self, nome, preco, quantidade):
        self.id = gerar_id()
        self.nome = nome
        self.preco = float(preco)
        self.quantidade = int(quantidade)

class Estoque:
    def __init__(self):
        self.produtos = {}

    def adicionar_produto(self, produto):
        self.produtos[produto.id] = produto

    def buscar_produto(self, produto_id):
        return self.produtos.get(produto_id)
    
    def listar_produtos(self):
        return list(self.produtos.values())

class Transacao:
    def __init__(self, valor, descricao, tipo):
        self.id = gerar_id()
        self.valor = valor
        self.descricao = descricao
        self.tipo = tipo
        self.data = datetime.now()
            
class Financeiro:
    def __init__(self):
        self.transacoes = []
        
    def registrar_transacao(self, transacao):
        self.transacoes.append(transacao)
        
    def saldo(self):
        entradas = sum(t.valor for t in self.transacoes if t.tipo == "entrada")
        saidas = sum(t.valor for t in self.transacoes if t.tipo == "saida")
        return entradas - saidas
class Venda:
    def __init__(self, cliente):
        self.id = gerar_id()
        self.cliente = cliente
        self.itens = []
        self.total = 0
        self.data = datetime.now()

    def adicionar_item(self, produto, quantidade):
        if produto.quantidade < quantidade:
            raise ValueError("Estoque insuficiente")
        
        produto.quantidade -= quantidade
        subtotal = produto.preco * quantidade
        self.itens.append({
            "produto": produto.nome,
            "quantidade": quantidade,
            "subtotal": subtotal
        })
        self.total += subtotal

class SistemaEmpresarial:
    def __init__(self):
        self.funcionarios = {}
        self.clientes = {}
        self.estoque = Estoque()
        self.financeiro = Financeiro()
        self.vendas = []
    
    def contratar_funcionario(self, funcionario):
        self.funcionarios[funcionario.id] = funcionario
    
    def pagar_salario(self, funcionario_id):
        funcionario = self.funcionarios.get(funcionario_id)
        if not funcionario:
            raise ValueError("Funcionário não encontrado")
        
        self.financeiro.registrar_transacao(
            Transacao(funcionario.salario, f"Salário {funcionario.nome}, {funcionario.cargo}", "saida")
        )
    
    def cadastrar_cliente(self, cliente):
        self.clientes[cliente.id] = cliente
    
    def cadastrar_produto(self, produto):
        self.estoque.adicionar_produto(produto)
    
    def realizar_venda(self, venda):
        self.vendas.append(venda)
        self.financeiro.registrar_transacao(
            Transacao(venda.total, f"Venda {venda.id}", "entrada")
        )
    
    def salvar(self, arquivo="empresa.json"):
        dados = {
            "saldo": self.financeiro.saldo(),
            "produtos": [vars(p) for p in self.estoque.listar_produtos()],
            "clientes": [vars(c) for c in self.clientes.values()],
            "funcionarios": [vars(f) for f in self.funcionarios.values()],
        }
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, default=str)

if __name__ == "__main__":
    sistema = SistemaEmpresarial()
    
    f1 = Funcionario("Roberto da Silva", "robertodasilva@empresa.com", "Gerente", 5000)
    sistema.contratar_funcionario(f1)
    
    c1 = Cliente("Tiago Maya", "tiago_maya@gmail.com")
    sistema.cadastrar_cliente(c1)
    
    p1 = Produto("Notebook ASUS Pro", 2990.99, 17)
    p2 = Produto("Joystick", 100.99, 5)
    p3 = Produto("Whopper BK", 40.50, 100)
    sistema.cadastrar_produto(p1)
    sistema.cadastrar_produto(p2)
    sistema.cadastrar_produto(p3)
    
    carrinho = Venda(c1)
    carrinho.adicionar_item(p1, 1)
    carrinho.adicionar_item(p2, 2)
    carrinho.adicionar_item(p3, 6)

    sistema.realizar_venda(carrinho)
    
    sistema.pagar_salario(f1.id)
    
    print("Saldo atual: ", sistema.financeiro.saldo())
    print("Estoque restante: ", p1.quantidade)
    print("Estoque restante: ", p2.quantidade)
    print("Estoque restante: ", p3.quantidade)
    
    sistema.salvar()