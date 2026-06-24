from bloco import Bloco
from posicoes import Posicoes # importa posicoes para definir as células de cada peça

class LBloco(Bloco):
    def __init__(self):
        super().__init__(id = 1)    # chama o construtor da classe com ID 1 (define a cor)
        self.celulas = {            # dicionário com as 4 rotações da peça (0, 1, 2, 3)
            0: [Posicoes(0,2), Posicoes(1,0), Posicoes(1, 1), Posicoes(1, 2)], #padrao
            1: [Posicoes(0,1), Posicoes(1,1), Posicoes(2, 1), Posicoes(2, 2)], #90 graus
            2: [Posicoes(1,0), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 0)], #180
            3: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 1), Posicoes(2, 1)]  #270
        }
        self.mover(0, 3)  #desloca a peça 3 colunas a direita ao nascer(p centralizar)

class JBloco(Bloco):
    def __init__(self):                 #espelho do bloco L
        super().__init__(id = 2)
        self.celulas = {
            0: [Posicoes(0,0), Posicoes(1,0), Posicoes(1, 1), Posicoes(1, 2)],
            1: [Posicoes(0,1), Posicoes(0,2), Posicoes(1, 1), Posicoes(2, 1)],
            2: [Posicoes(1,0), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 2)],
            3: [Posicoes(0,1), Posicoes(1,1), Posicoes(2, 0), Posicoes(2, 1)]
        }
        self.mover(0, 3)

class IBloco(Bloco):
    def __init__(self):
        super().__init__(id = 3)
        self.celulas = {
            0: [Posicoes(1,0), Posicoes(1,1), Posicoes(1, 2), Posicoes(1, 3)],
            1: [Posicoes(0,2), Posicoes(1,2), Posicoes(2, 2), Posicoes(3, 2)],
            2: [Posicoes(2,0), Posicoes(2,1), Posicoes(2, 2), Posicoes(2, 3)],
            3: [Posicoes(0,1), Posicoes(1,1), Posicoes(2, 1), Posicoes(3, 1)]
        }
        self.mover(-1, 3)  # sobe 1 linha e desloca 3 colunas (ajusta posição inicial)

class OBloco(Bloco):
    def __init__(self):
        super().__init__(id = 4)
        self.celulas = {
            0: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 0), Posicoes(1, 1)],
            1: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 0), Posicoes(1, 1)],
            2: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 0), Posicoes(1, 1)],
            3: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 0), Posicoes(1, 1)]
        }
        self.mover(0, 4)    #centraliza mais a direita

class SBloco(Bloco):
    def __init__(self):
        super().__init__(id = 5)
        self.celulas = {
            0: [Posicoes(0,1), Posicoes(0,2), Posicoes(1, 0), Posicoes(1, 1)],
            1: [Posicoes(0,1), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 2)],
            2: [Posicoes(1,1), Posicoes(1,2), Posicoes(2, 0), Posicoes(2, 1)],
            3: [Posicoes(0,0), Posicoes(1,0), Posicoes(1, 1), Posicoes(2, 1)]
        }
        self.mover(0, 3)

class TBloco(Bloco):
    def __init__(self):
        super().__init__(id = 6)
        self.celulas = {
            0: [Posicoes(0,1), Posicoes(1,0), Posicoes(1, 1), Posicoes(1, 2)],
            1: [Posicoes(0,1), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 1)],
            2: [Posicoes(1,0), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 1)],
            3: [Posicoes(0,1), Posicoes(1,0), Posicoes(1, 1), Posicoes(2, 1)]
        }
        self.mover(0, 3)

class ZBloco(Bloco):
    def __init__(self):
        super().__init__(id = 7)
        self.celulas = {
            0: [Posicoes(0,0), Posicoes(0,1), Posicoes(1, 1), Posicoes(1, 2)],
            1: [Posicoes(0,2), Posicoes(1,1), Posicoes(1, 2), Posicoes(2, 1)],
            2: [Posicoes(1,0), Posicoes(1,1), Posicoes(2, 1), Posicoes(2, 2)],
            3: [Posicoes(0,1), Posicoes(1,0), Posicoes(1, 1), Posicoes(2, 0)]
        }
        self.mover(0, 3)