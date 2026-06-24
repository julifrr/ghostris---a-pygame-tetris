from cores import Cores
import pygame
from posicoes import Posicoes


class Bloco:
    def __init__(self, id):
        self.id = id
        self.celulas = {}
        self.tam_celula = 30
        self.deslocar_linhas = 0
        self.deslocar_colunas = 0
        self.estado_rotacao = 0
        self.cores = Cores.cores_celulas()

    def mover(self, linhas, colunas):
        self.deslocar_linhas += linhas
        self.deslocar_colunas += colunas

    def posicoes_celulas(self):
        tiles = self.celulas[self.estado_rotacao]
        tiles_movidas = []
        for posicoes in tiles:
            posicoes = Posicoes(posicoes.linhas + self.deslocar_linhas, posicoes.colunas + self.deslocar_colunas)
            tiles_movidas.append(posicoes)
        return tiles_movidas

    def rotacao(self):
        self.estado_rotacao += 1
        if self.estado_rotacao == len(self.celulas):
            self.estado_rotacao = 0

    def durante_rotacao(self):
        self.estado_rotacao -= 1
        if self.estado_rotacao < 0:
            self.estado_rotacao = len(self.celulas) - 1

    def draw(self, tela, offset_x, offset_y):
        tiles = self.posicoes_celulas()
        for tile in tiles:
            borda = 2
            borda_rect = pygame.Rect(
                offset_x + tile.colunas * self.tam_celula - borda,
                offset_y + tile.linhas * self.tam_celula - borda,
                self.tam_celula - 1 + borda * 2,
                self.tam_celula - 1 + borda * 2
            )
            tile_rect = pygame.Rect(
                offset_x + tile.colunas * self.tam_celula,
                offset_y + tile.linhas * self.tam_celula,
                self.tam_celula - 1,
                self.tam_celula - 1
            )
            pygame.draw.rect(tela, (255, 255, 255), borda_rect)
            pygame.draw.rect(tela, self.cores[self.id], tile_rect)
