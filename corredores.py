class Corredores:
    def __init__(self, nome, velocidade, poder, manobrabilidade):
        self.nome = nome
        self.velocidade = velocidade
        self.poder = poder
        self.manobrabilidade = manobrabilidade
    
    def get_info(self, nome, velocidade, poder, manobrabilidade):
        print(f"O nome do jogador escolhido é {self.nome}, sua velocidade é {self.velocidade}, o poder é {self.poder} e a manobrabilidade {self.manobrabilidade}")

    def __str__(self):
        return self.nome



