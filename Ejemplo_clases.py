# pylint: disable=no-member

import pygame  # Para gráficos y eventos

# Inicializamos Pygame
pygame.init()

# Configuramos la pantalla
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Super Mario Basico")

# Colores
NEGRO = (0, 0, 0)
ROJO = (255, 0, 0)


# Clase Personaje


class Personaje:
    def __init__(self, x, y):  # Constructor: crea el objeto con posición inicial
        self.x = x  # Atributo: posición horizontal
        self.y = y  # Atributo: posición vertical
        self.velocidad_x = 0  # Atributo: velocidad horizontal
        self.velocidad_y = 0  # Atributo: velocidad vertical (para salto)
        self.ancho = 50  # Atributo: tamaño
        self.alto = 50
        self.en_suelo = True  # Atributo: ¿está en el suelo?

    def mover(self):  # Método: actualiza la posición
        self.x += self.velocidad_x  # Mueve horizontal
        self.y += self.velocidad_y  # Mueve vertical

        # Gravedad simple: si no está en suelo, cae
        if self.y < ALTO - self.alto:  # Si no toca el piso
            self.velocidad_y += 1  # Aumenta velocidad hacia abajo (gravedad)
        else:
            self.y = ALTO - self.alto  # Detiene en el piso
            self.velocidad_y = 0
            self.en_suelo = True

        # Limites de pantalla
        if self.x < 0:
            self.x = 0
        if self.x > ANCHO - self.ancho:
            self.x = ANCHO - self.ancho

    def saltar(self):  # Método: hace saltar si está en suelo
        if self.en_suelo:
            self.velocidad_y = -20  # Impulso hacia arriba
            self.en_suelo = False

    def dibujar(self):  # Método: dibuja en pantalla
        # Dibuja un rectángulo rojo como "Mario"
        pygame.draw.rect(
            pantalla, ROJO, (self.x, self.y, self.ancho, self.alto))


# Creamos un objeto de la clase Personaje (¡instanciamos!)
mario = Personaje(100, ALTO - 50)  # Empieza en x=100, en el piso

# Reloj y variable de ejecución
reloj = pygame.time.Clock()
ejecutando = True

# Bucle principal
while ejecutando:
    pantalla.fill(NEGRO)  # Limpia la pantalla

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:  # Salto con espacio
                mario.saltar()

    # Movimiento con teclas
    teclas = pygame.key.get_pressed()
    mario.velocidad_x = 0  # Reinicia velocidad horizontal
    if teclas[pygame.K_LEFT]:
        mario.velocidad_x = -5  # Izquierda
    if teclas[pygame.K_RIGHT]:
        mario.velocidad_x = 5   # Derecha

    # Actualiza y dibuja el objeto
    mario.mover()    # Llama al método mover
    mario.dibujar()  # Llama al método dibujar

    # Actualiza pantalla
    pygame.display.flip()
    reloj.tick(60)  # 60 FPS

# Salir
pygame.quit()
