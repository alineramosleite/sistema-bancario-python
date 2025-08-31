from abc import ABC, abstractmethod
from datetime import datetime

# --------------------- Classes de Cliente ---------------------

class Cliente:
    """Classe base para clientes"""
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

class PessoaFisica(Cliente):
    """Cliente pessoa física"""
    def __init__(self, nome, cpf):
        super().__init__(nome, cpf)

# --------------------- Classes de Conta ---------------------

class Conta:
    """Classe base para contas"""
    _id_conta = 1  # contador para gerar números de conta sequenciais

    def __init__(self, cliente, saldo_inicial=0, limite=500, limite_saques=3):
        self.cliente = cliente
        self.agencia = str(Conta._id_conta).zfill(4)
        self.numero_conta = str(Conta._id_conta).zfill(5)
        Conta._id_conta += 1
        self.saldo = saldo_inicial
        self.limite = limite
        self.numero_saques = 0
        self.limite_saques = limite_saques
        self.historico = Historico()

    def depositar(self, valor):
        if valor <= 0:
            print("Erro: Valor inválido para depósito.")
            return
        self.saldo += valor
        self.historico.adicionar_transacao(Deposito(valor))
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")

    def sacar(self, valor):
        if self.numero_saques >= self.limite_saques:
            print("Erro: Número máximo de saques excedido.")
            return
        if valor <= 0:
            print("Erro: Valor inválido para saque.")
            return
        if valor > self.limite:
            print(f"Erro: Valor excede o limite de R$ {self.limite:.2f}")
            return
        if valor > self.saldo:
            print("Erro: Saldo insuficiente.")
            return

        self.saldo -= valor
        self.numero_saques += 1
        self.historico.adicionar_transacao(Saque(valor))
        print(f"Saque de R$ {valor:.2f} realizado com sucesso!")

    def exibir_extrato(self):
        print("\n==== Extrato ====")
        self.historico.mostrar()
        print(f"Saldo atual: R$ {self.saldo:.2f}")
        print("=================\n")

class ContaCorrente(Conta):
    """Conta corrente herda de Conta"""
    pass

# --------------------- Histórico e Transações ---------------------

class Historico:
    """Guarda o histórico de transações"""
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append(transacao)

    def mostrar(self):
        if not self.transacoes:
            print("Nenhuma movimentação realizada.")
        else:
            for t in self.transacoes:
                print(t)

class Transacao(ABC):
    """Classe abstrata para transações"""
    def __init__(self, valor):
        self.valor = valor
        self.data = datetime.now()

    @abstractmethod
    def __str__(self):
        pass

class Saque(Transacao):
    def __str__(self):
        return f"Saque: R$ {self.valor:.2f} - {self.data.strftime('%d/%m/%Y %H:%M:%S')}"

class Deposito(Transacao):
    def __str__(self):
        return f"Depósito: R$ {self.valor:.2f} - {self.data.strftime('%d/%m/%Y %H:%M:%S')}"

# --------------------- Sistema Bancário ---------------------

def menu():
    print("""
==== Sistema Bancário ====
1 - Criar usuário
2 - Criar conta
3 - Depositar
4 - Sacar
5 - Extrato
6 - Listar contas
7 - Sair
""")

def filtrar_usuario(cpf, usuarios):
    for u in usuarios:
        if u.cpf == cpf:
            return u
    return None

def listar_contas(contas):
    print("\n==== Contas cadastradas ====")
    if not contas:
        print("Nenhuma conta cadastrada.")
        return
    for c in contas:
        print(f"Agência: {c.agencia} | Conta: {c.numero_conta} | Titular: {c.cliente.nome}")
    print("============================\n")

# --------------------- Função principal ---------------------

def main():
    usuarios = []
    contas = []

    while True:
        menu()
        opc = input("Escolha uma opção: ")

        if opc == "1":
            nome = input("Nome do usuário: ")
            cpf = input("CPF do usuário: ")
            if filtrar_usuario(cpf, usuarios):
                print("Erro: Usuário já cadastrado.")
                continue
            usuarios.append(PessoaFisica(nome, cpf))
            print(f"Usuário {nome} cadastrado com sucesso!")

        elif opc == "2":
            cpf = input("CPF do usuário: ")
            usuario = filtrar_usuario(cpf, usuarios)
            if not usuario:
                print("Erro: Usuário não encontrado. Crie o usuário primeiro.")
                continue
            conta = ContaCorrente(usuario)
            contas.append(conta)
            print(f"Conta criada!\nAgência: {conta.agencia}\nConta: {conta.numero_conta}\nTitular: {usuario.nome}")

        elif opc == "3":
            numero = input("Número da conta: ")
            conta = next((c for c in contas if c.numero_conta == numero), None)
            if not conta:
                print("Conta não encontrada.")
                continue
            try:
                valor = float(input("Valor do depósito: "))
                conta.depositar(valor)
            except ValueError:
                print("Erro: Digite um valor numérico.")

        elif opc == "4":
            numero = input("Número da conta: ")
            conta = next((c for c in contas if c.numero_conta == numero), None)
            if not conta:
                print("Conta não encontrada.")
                continue
            try:
                valor = float(input("Valor do saque: "))
                conta.sacar(valor)
            except ValueError:
                print("Erro: Digite um valor numérico.")

        elif opc == "5":
            numero = input("Número da conta: ")
            conta = next((c for c in contas if c.numero_conta == numero), None)
            if not conta:
                print("Conta não encontrada.")
                continue
            conta.exibir_extrato()

        elif opc == "6":
            listar_contas(contas)

        elif opc == "7":
            print("Sistema bancário encerrado.")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
