class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.ligado = False
        self.velocidade = 0  # atributo para controlar a velocidade

    def ligar(self):
        if not self.ligado:
            self.ligado = True
            print("O carro está ligado.")
        else:
            print("O carro já está ligado.")

    def desligar(self):
        if self.ligado:
            self.ligado = False
            self.velocidade = 0  # ao desligar, velocidade zera
            print("O carro está desligado.")
        else:
            print("O carro já está desligado.")

    def acelerar(self, valor):
        if self.ligado:
            if valor > 0:
                self.velocidade += valor
                print(f"O carro acelerou {valor} km/h. Velocidade atual: {self.velocidade} km/h")
            else:
                print("O valor de aceleração deve ser positivo.")
        else:
            print("O carro precisa estar ligado para acelerar.")

    def frear(self, valor):
        if valor > 0:
            self.velocidade -= valor
            if self.velocidade < 0:
                self.velocidade = 0
            print(f"O carro freou {valor} km/h. Velocidade atual: {self.velocidade} km/h")
        else:
            print("O valor de frenagem deve ser positivo.")

    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")
        print(f"Ligado: {'Sim' if self.ligado else 'Não'}")
        print(f"Velocidade atual: {self.velocidade} km/h")


# --- Testando a classe ---
meu_carro = Carro("Toyota", "Corolla", 2020)

meu_carro.exibir_informacoes()
meu_carro.ligar()
meu_carro.acelerar(50)
meu_carro.frear(20)
meu_carro.desligar()
