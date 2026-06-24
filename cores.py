class Cores:
    vazio = (0, 0, 0)
    ciano = (0, 255, 255)
    vermelho = (255, 0, 0)
    roxo = (128, 0, 128)
    amarelo = (255, 255, 0)
    branco = (255, 255, 255)
    laranja = (255, 128, 0)
    lilas = (128, 0, 255)
    vinho = (128, 0, 0)
    marrom = (64, 0, 0)
    preto = (0, 0, 0)
    cinza_claro = (192, 192, 192)
    cinza_claro_medio =(160, 160, 160)
    cinza_escuro  = (64, 64, 64)
    azul_fantasma = (112, 162, 181)
    verde_lima = (57, 255, 20)
    verde_beetle = (148, 184, 44)
    roxo_neon = (186, 85, 211)
    roxo_escuro = (90, 0, 90)
    vinho_lidia = (143, 0, 255)
    vermelho_terno = (180, 20, 20)
    branco_listra = (240, 240, 240)
    preto_listra = (25, 25, 28)
    laranja_verme = (232, 93, 4)
    verde_musical = (79, 152, 60)


    @classmethod
    def cores_celulas(cls): #pro level da classe
        return [cls.vazio, cls.branco_listra, cls.vermelho_terno, cls.vinho_lidia, cls.roxo_neon,  cls.verde_beetle, cls.azul_fantasma, cls.laranja_verme, cls.preto_listra]
          # retorna uma lista onde o índice representa o ID do bloco
          # índice 0 = célula vazia (preto), índices 1–7 = cores dos 7 tipos de peça, índice 8 = preto-listra
