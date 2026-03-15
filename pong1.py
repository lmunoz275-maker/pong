import pygame
from pygame.locals import *
import random
import os.path

VENTANA_HORIZONTAL = 800
VENTANA_VERTICAL   = 600
FPS  = 60
blanco = (176, 196, 207)

carpeta_juego = os.path.dirname(__file__)

class pelotagoku:
    def __init__(self, fichero_imagen):
        imagen_original = pygame.image.load(fichero_imagen).convert_alpha()
        self.image = pygame.transform.scale(imagen_original, (40, 40))
        self.ancho, self.alto = self.image.get_size()
        self.x = VENTANA_HORIZONTAL / 2 - self.ancho / 2
        self.y = VENTANA_VERTICAL   / 2 - self.alto  / 2
        self.dir_x = random.choice([-5, 5])
        self.dir_y = random.choice([-5, 5])

    def mover(self):
        self.x += self.dir_x
        self.y += self.dir_y

    def rebotar(self):
        if self.y <= 0:
            self.dir_y = -self.dir_y
        if self.y + self.alto >= VENTANA_VERTICAL:
            self.dir_y = -self.dir_y

    def reiniciar(self):
        self.x = VENTANA_HORIZONTAL / 2 - self.ancho / 2
        self.y = VENTANA_VERTICAL   / 2 - self.alto  / 2
        self.dir_x = -self.dir_x
        self.dir_y = random.choice([-5, 5])


class raquetas:
    def __init__(self):
        imagen_original = pygame.image.load(os.path.join(carpeta_juego, 'chi.png')).convert_alpha()
        self.imagen = pygame.transform.scale(imagen_original, (40, 120))
        self.ancho, self.alto = self.imagen.get_size()
        self.x     = 0
        self.y     = VENTANA_VERTICAL / 2 - self.alto / 2
        self.dir_y = 0

    def mover(self):
        self.y += self.dir_y
        if self.y <= 0:
            self.y = 0
        if self.y + self.alto >= VENTANA_VERTICAL:
            self.y = VENTANA_VERTICAL - self.alto

    def ia_mover(self, pelota):
        centro = self.y + self.alto / 2
        if   centro > pelota.y + pelota.alto / 2: self.dir_y = -3
        elif centro < pelota.y + pelota.alto / 2: self.dir_y =  3
        else:                                      self.dir_y =  0
        self.y += self.dir_y
        if self.y <= 0:                            self.y = 0
        if self.y + self.alto >= VENTANA_VERTICAL: self.y = VENTANA_VERTICAL - self.alto

    def golpe(self, pelota):
        if (pelota.x < self.x + self.ancho
                and pelota.x > self.x
                and pelota.y + pelota.alto > self.y
                and pelota.y < self.y + self.alto):
            pelota.dir_x = -pelota.dir_x
            pelota.x     = self.x + self.ancho

    def ia_golpe(self, pelota):
        if (pelota.x + pelota.ancho > self.x
                and pelota.x < self.x + self.ancho
                and pelota.y + pelota.alto > self.y
                and pelota.y < self.y + self.alto):
            pelota.dir_x = -pelota.dir_x
            pelota.x     = self.x - pelota.ancho


def main():
    pygame.init()
    ventana = pygame.display.set_mode((VENTANA_HORIZONTAL, VENTANA_VERTICAL))
    pygame.display.set_caption("Pong 2")

    pelota    = pelotagoku(os.path.join(carpeta_juego, '1d269c9033f6ef6.png'))
    raqueta_1 = raquetas(); raqueta_1.x = 20
    raqueta_2 = raquetas(); raqueta_2.x = VENTANA_HORIZONTAL - 20 - raqueta_2.ancho

    reloj          = pygame.time.Clock()
    fuente         = pygame.font.Font(None, 60)
    puntos_jugador = 0
    puntos_ia      = 0
    jugando        = True

    while jugando:
        ventana.fill(blanco)

        # ── Eventos principales ──────────────────────────
        for event in pygame.event.get():
            if event.type == QUIT:
                jugando = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w: raqueta_1.dir_y = -5
                if event.key == pygame.K_s: raqueta_1.dir_y =  5
            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_w, pygame.K_s):
                    raqueta_1.dir_y = 0

        # ──  (FUERA del for event) ──────
        if pelota.x <= 0:
            puntos_ia += 1
            pelota.reiniciar()

        if pelota.x + pelota.ancho >= VENTANA_HORIZONTAL:
            puntos_jugador += 1
            pelota.reiniciar()

        # ── Física ────────────────────────────
        pelota.mover()
        pelota.rebotar()
        raqueta_1.mover()
        raqueta_2.ia_mover(pelota)
        raqueta_1.golpe(pelota)
        raqueta_2.ia_golpe(pelota)

        # ── Dibujar ───────────────────────────
        ventana.blit(pelota.image,    (pelota.x,    pelota.y))
        ventana.blit(raqueta_1.imagen,(raqueta_1.x, raqueta_1.y))
        ventana.blit(raqueta_2.imagen,(raqueta_2.x, raqueta_2.y))

        texto = fuente.render(f"{puntos_jugador}  -  {puntos_ia}", True, (0, 0, 0))
        ventana.blit(texto, (VENTANA_HORIZONTAL // 2 - 60, 20))

        pygame.display.flip()
        reloj.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()