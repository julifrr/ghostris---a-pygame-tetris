from cmath import rect

import pygame
from cores import Cores


class Grade:
    def __init__(self):
        self.num_linhas = 20
        self.num_colunas = 10
        self.tam_celula = 30   # cada célula ocupa 30x30 pixels na tela
        self.grade = [[0 for j in range(self.num_colunas)] for i in range(self.num_linhas)] # cria a grade como uma matriz 20x10 de zeros (células vazias)
        self.cores = Cores.cores_celulas()   # carrega a lista de cores pelo ID do bloco
        print(self.cores)

    def print_grade(self):   #Método de depuração imprime a grade no terminal
        for linhas in range(self.num_linhas):
            for colunas in range(self.num_colunas):
                print(self.grade[linhas][colunas], end = ' ')   # imprime valor da célula sem quebrar linha
            print()    # quebra de linha ao fim de cada linha da grade

    def dentro(self, linhas, colunas):# verifica se uma coordenada está dentro dos limites da grade
        if  linhas >= 0 and linhas < self.num_linhas and colunas >= 0 and colunas < self.num_colunas:
            return True
        return False

    def esta_vazio(self, linhas, colunas): # verifica se a célula não tem nenhum bloco (valor == 0)
        if self.grade[linhas][colunas] == 0:
            return True
        return False

    def linha_cheia(self, linhas): # verifica se todas as colunas de uma linha têm blocos
        for colunas in range(self.num_colunas):
            if self.grade[linhas][colunas] == 0: # achou célula vazia -> linha não está cheia
                return False
        return True  # nenhuma célula vazia encontrada -> linha está completa

    def limpar_linha(self, linhas): # zera todas as células de uma linha (apaga ela)
        for colunas in range(self.num_colunas):
            self.grade[linhas][colunas] = 0

    def mover_linha(self, linhas, num_linhas):  # copia uma linha para baixo (usado após limpar linhas)
        for colunas in range(self.num_colunas):
            self.grade[linhas+num_linhas][colunas] = self.grade[linhas][colunas] # copia célula para baixo
            self.grade[linhas][colunas] = 0  # apaga a posição original

    def limpar_todas_linhas(self):   # encontra, limpa e reorganiza todas as linhas completas
        completo = 0                    # conta quantas linhas foram limpas
        for linhas in range(self.num_linhas -1, 0, -1):   # percorre de BAIXO para cima
            if self.linha_cheia(linhas):
                self.limpar_linha(linhas)  # apaga a linha cheia
                completo += 1              # incrementa o contador
            elif completo > 0:
                self.mover_linha(linhas, completo)   # desce a linha pelo número de linhas já limpas abaixo
        return completo   # retorna quantas linhas foram limpas (usado para calcular pontos)

    def reset(self):   # zera toda a grade para reiniciar o jogo
        for linhas in range(self.num_linhas):
            for colunas in range(self.num_colunas):
                self.grade[linhas][colunas] = 0

    def draw(self, tela):  # desenha a grade na tela pixel a pixel
        for linhas in range(self.num_linhas):
            for colunas in range(self.num_colunas):
                valor_celula = self.grade[linhas][colunas]    # pega o ID do bloco nessa célula (0 = vazia)
                # calcula o retângulo da célula: +41 e +11 são os deslocamentos da grade na janela  vvv
                celula_rect = pygame.Rect(
                    colunas * self.tam_celula + 41,     # x = empurra 41pxs pra direita
                    linhas * self.tam_celula + 11,      # y = empurra 11pxs pra baixo
                    self.tam_celula - 1,                # largura (1px a menos cria espaçamento entre células)
                    self.tam_celula - 1                 # altura  ''
                )
                pygame.draw.rect(tela, self.cores[valor_celula], celula_rect)  # desenha a célula com a cor do ID
