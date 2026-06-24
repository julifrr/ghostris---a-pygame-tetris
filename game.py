from grid import Grade
from blocos2 import *
import random
import pygame

class Game:
    def __init__(self):
        self.grade = Grade()  # cria a grade 20x10
        # lista com uma instância de cada tipo de peça -> usada como "saco" para sorteio SEM repetição
        self.blocos2 = [IBloco(), JBloco(), LBloco(), OBloco(), SBloco(), TBloco(), ZBloco()]
        self.bloco_atual = self.blocos_aleatorios()  # sorteia a peça que está caindo AGORA
        self.prox_bloco = self.blocos_aleatorios()  # sorteia a PROX peça (mostrada no painel)
        self.game_over = False  # controla se o jogo acabou
        self.score = 0  # pontuação inicial
        self.musica_rotacao = pygame.mixer.Sound('musicas/rotacao.ogg')  # som ao rotacionar peça
        self.musica_limpar_linha = pygame.mixer.Sound('musicas/clear.ogg')  # som ao limpar linha

        pygame.mixer.music.load("musicas/Main Titles (From ＂Beetlejuice＂ Soundtrack).ogg")  # música de fundo
        pygame.mixer.music.play(-1, start=35.0)  # toca em loop infinito a partir dos 35 segundos

    def update_score(self, lines_limpas, mover_linha_pontos): # atualiza a pontuação
        if lines_limpas == 1:
            self.score += 100
        elif lines_limpas == 2:
            self.score += 300
        elif lines_limpas == 3:
            self.score += 500
        self.score += mover_linha_pontos    # soma pontos por descer manualmente (1 por linha)

    def blocos_aleatorios(self): # sorteia uma peça do "saco" (sem repetição até esvaziar)
        if len(self.blocos2) == 0:  # se o saco esvaziou -> reabastece com todas as peças
            self.blocos2 = [IBloco(), JBloco(), LBloco(), OBloco(), SBloco(), TBloco(), ZBloco()]
        bloco = random.choice(self.blocos2)  # escolhe uma peça aleatória do saco
        self.blocos2.remove(bloco)  # remove do saco para não repetir
        return bloco

    def mover_esquerda(self):  # move a peça atual uma coluna para a esquerda
        self.bloco_atual.mover(0, -1)  # tenta mover a coluna em -1
        if self.bloco_dentro() == False or self.encaixe_blocos() == False: #ve se a peça saiu ou bateu em outra
            self.bloco_atual.mover(0, 1) # desfaz o movimento

    def mover_direita(self):   #move a peça atual uma coluna para a direita
        self.bloco_atual.mover(0, 1)
        if self.bloco_dentro() == False or self.encaixe_blocos() == False:
            self.bloco_atual.mover(0, -1)

    def mover_baixo(self):   #move a peça atual uma linha para baixo
        self.bloco_atual.mover(1, 0)
        if self.bloco_dentro() == False or self.encaixe_blocos() == False:
            self.bloco_atual.mover(-1, 0)  #desfaz o movimento
            self.bloqueio_bloco()   #fixa a peça na grade

    def bloqueio_bloco(self):   #fixa a peça atual na grade e prepara a próx
        tiles = self.bloco_atual.posicoes_celulas()  #pega as coordenadas das 4 células da peça
        for posicoes in tiles:
            #grava o id da peça na grade, nas posições que ela ocupa
            self.grade.grade[posicoes.linhas][posicoes.colunas] = self.bloco_atual.id
        self.bloco_atual = self.prox_bloco # a prox peça vira a atual
        self.prox_bloco = self.blocos_aleatorios()  #sorteia a prox peça
        linhas_limpas =  self.grade.limpar_todas_linhas()  #verifica a linha limpa completa
        if linhas_limpas > 0:
            self.musica_limpar_linha.play()
            self.update_score(linhas_limpas, 0) #pontua pelas linhas linhas
        if self.encaixe_blocos() == False:   #ve se a prox peça ja nasce colidindo com outra
            self.game_over = True            #da game over se sim

    def reset(self):   #reinicia o jogo
        self.grade.reset()  #zera a grade
        self.blocos2 = [IBloco(), JBloco(), LBloco(), OBloco(), SBloco(), TBloco(), ZBloco()]
        self.bloco_atual = self.blocos_aleatorios() #nova peça atual
        self.prox_bloco = self.blocos_aleatorios()  #nova prox peça
        self.score = 0    #zera o score
        self.game_over = False  #reseta estado de fim de jogo

    def encaixe_blocos(self):  #ve se o bloco atual nao esta colidindo com os blocos ja fixos
        tiles = self.bloco_atual.posicoes_celulas()
        for tile in tiles:
            if self.grade.esta_vazio(tile.linhas, tile.colunas) == False: #se a celula ta ocupada -> detecta colisao
                return False
        return True


    def rotacao(self):  #rotaciona a peça atual
        self.bloco_atual.rotacao()
        if self.bloco_dentro() == False or self.encaixe_blocos() == False: #se a rotaçao ficar invalida ->
            self.bloco_atual.durante_rotacao()  #-> rotaciona de volta
        else:
            self.musica_rotacao.play()

    def bloco_dentro(self): # verifica se todas as células da peça estão dentro da grade
        tiles = self.bloco_atual.posicoes_celulas()
        for tile in tiles:
            if self.grade.dentro(tile.linhas, tile.colunas) == False:
                return False  #alguma celula saiu dos limites
        return True

    def draw(self, tela, prox_rect):  #desenha o jogo: grade, peça atual e próxima peça
        self.grade.draw(tela)               #desenha todas as células fixadas na grade
        self.bloco_atual.draw(tela, 41, 11) #desenha a peça caindo

        tiles = self.prox_bloco.posicoes_celulas()  # posições da próxima peça
        tam   = self.prox_bloco.tam_celula          # tamanho de cada célula

        # calcula os limites da peça para centralizar no painel 'next'
        min_col   = min(t.colunas for t in tiles)
        max_col   = max(t.colunas for t in tiles)
        min_linha = min(t.linhas  for t in tiles)
        max_linha = max(t.linhas  for t in tiles)

        largura_peca = (max_col   - min_col   + 1) * tam
        altura_peca  = (max_linha - min_linha + 1) * tam

        #calcula os deslocamentos para centralizar a peça dentro do retângulo prox_rect
        offset_x = prox_rect.centerx - largura_peca // 2 - min_col   * tam
        offset_y = prox_rect.centery - altura_peca  // 2 - min_linha * tam

        self.prox_bloco.draw(tela, offset_x, offset_y)  #desenha a próxima peça centralizada no painel

