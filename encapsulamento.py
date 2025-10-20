class ContaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo # atributo privado saldo

    def get_saldo(self): # método getter pegando o atributo privado saldo para leitura e retornando seu valor
        return self.__saldo

    def depositar(self, valor): # método para adicionar dinheiro na conta
        if valor > 0:
            self.__saldo += valor # 
            print(f"Depósito de R${valor} realizado com sucesso!")
        else:
            print("Valor inválido para depósito.")

    def sacar(self, valor): # método para sacar dinheiro da conta
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R${valor} realizado com sucesso!")
        else:
            print("Saldo insuficiente ou valor inválido.")


# --- Testando 'conta bancária' com encapsulamento ---
conta = ContaBancaria("Letícia", 500)

print("Saldo inicial:", conta.get_saldo()) # acessando o saldo inicial via método getter

conta.sacar(100)   # saque válido 
conta.sacar(0)     # valor inválido (zero)
conta.sacar(600)   # maior que o saldo
conta.sacar(-50)   # valor negativo

print("Saldo final:", conta.get_saldo())
