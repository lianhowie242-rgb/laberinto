import pygame
import sys
import time
import os

# --- FUNCIÓN PARA EL .EXE (INDISPENSABLE) ---
def resource_path(relative_path):
    """ Obtiene la ruta absoluta de los recursos para que el .exe no falle """
    try:
        # PyInstaller crea una carpeta temporal y guarda la ruta en _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# --- CONFIGURACIÓN DE AUDIO ---
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()

canal_pasos = pygame.mixer.Channel(0)
canal_efectos = pygame.mixer.Channel(1)

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Laberinto Accesible - Lian")

# Colores
NEGRO = (10, 10, 10)
CYAN = (0, 255, 255)
AMARILLO = (255, 255, 0)
ROJO = (255, 50, 50)
VERDE = (0, 255, 100)
BLANCO = (255, 255, 255)

def buscar_y_cargar(nombre_base):
    # Buscamos en la ruta compatible con el ejecutable
    ruta_busqueda = resource_path(".")
    try:
        archivos = os.listdir(ruta_busqueda)
        for archivo in archivos:
            if nombre_base.lower() in archivo.lower() and archivo.endswith(".wav"):
                return pygame.mixer.Sound(resource_path(archivo))
    except:
        return None
    return None

# Carga de sonidos usando la nueva lógica
sfx_paso = buscar_y_cargar("paso")
sfx_hit = buscar_y_cargar("hit")
sfx_ganar = buscar_y_cargar("ganar")

# --- MAPAS ---
def crear_mapa_1():
    dibujo = [
        "111111111111111111111111111111",
        "100000000000000000000000000001",
        "100011101011111111111111111101",
        "111010001000000000000000000101",
        "100010111111111011111111110101",
        "101111111000001010000000010111", 
        "101000101111101010111111010101",
        "101011101000001010100001010101",
        "101010001011101010101101010101",
        "101010111010101010101001010101",
        "101010100010101010101011110101",
        "101010101110101010100000010101",
        "101010101000101010111111110101",
        "101010101011101010000000010101",
        "101010101010001011111111010101",
        "101010101010111000000001010111",
        "101010101010101111111101010101",
        "101010101010100000000101010101",
        "101010101010111111110101010101",
        "101000000010000000010101010101",
        "101010101011111111010101010101",
        "101010101000000001010101010101",
        "101010101111111101010101010101",
        "101010100000000101010101010101",
        "101010111111110101010101010101",
        "101010000000010101010101010101",
        "101011111111110101010101010101",
        "101000000000000100011000100201",
        "101111111111111111111111111101",
        "111111111111111111111111111111"
    ]
    return [[int(c) for c in fila] for fila in dibujo]

def crear_mapa_2():
    dibujo = [
        "111111111111111111111111111111",
        "100010000010000010000000000001",
        "100010111010111010111111111101", 
        "101000100010001010000010000001",
        "101111101111101011111010111111",
        "100000101000001000001010000001",
        "111110101011111111101011111101",
        "100000101010000000101000001101",
        "101111101010111110101111101011",
        "101000000010100010100000101011",
        "101011111110101010111110101011",
        "101010000000101010000010100011",
        "101010111111101011111010111101",
        "100010100000001000001000001101",
        "111010101111111111101111101101",
        "100010101000000000101000101101",
        "101110101011111110101010101101",
        "101000100000000010101010001101",
        "101011101111111010100011111101",
        "101010101011111011110001111101",
        "101011111111101011111111101101",
        "101000000000100000000000100101",
        "111111111101111111111110111101",
        "100000000100000000000010000101",
        "101111111111111111111011110101",
        "101000000000000000001010000101",
        "101011111111111111101010111111",
        "100010000000000000100010000201",
        "101111111111111111111111111101",
        "111111111111111111111111111111"
    ]
    return [[int(c) for c in fila] for fila in dibujo]

def crear_mapa_3():
    dibujo = [
        "111111111111111111111111111111",
        "100000000010000000001000000001",
        "100111111010111111101011111101",
        "101000001010100000001010000001",
        "101011101010101110101010111111",
        "101010101010101010101010000001",
        "101010101110101010111011111101",
        "100010000000100010000000001101",
        "111111111111111011111111101101",
        "100000000000001000000000101101",
        "101111111111101111111110101101",
        "101000000000100000000010101101",
        "101011111110111111111010101101",
        "101010000010000000001010101101",
        "101010111011111111101010101101",
        "101010101000000000101010101101",
        "101010101111111110101010101101",
        "101010100000000010101010101101",
        "101010111111111010101010101101",
        "101010000000001010101010101101",
        "101011111111101010101110101101",
        "101000000000101010100010101101",
        "101111111110101011111010101101",
        "100000000010101000001010101101",
        "111111111010111111101010111101",
        "100000001010000000101010000101",
        "101111101011111110101111111101",
        "101000001000000010000000000201",
        "101111111111111111111111111111",
        "111111111111111111111111111111"
    ]
    return [[int(c) for c in fila] for fila in dibujo]

MAPAS = [crear_mapa_1(), crear_mapa_2(), crear_mapa_3()]
TAM = 30
CELL = WIDTH // TAM
clock = pygame.time.Clock()

def mostrar_texto(texto, y, color=BLANCO, tamaño=42):
    font = pygame.font.SysFont("Arial", tamaño, True)
    surf = font.render(texto, True, color)
    rect = surf.get_rect(center=(WIDTH//2, y))
    screen.blit(surf, rect)

# --- BUCLE PRINCIPAL ---
for num_nivel, mapa in enumerate(MAPAS):
    pos = [2, 2] 
    jugando = True
    ganado = False
    tiempo_ganado = 0

    while jugando:
        screen.fill(NEGRO)
        for r in range(TAM):
            for c in range(TAM):
                if mapa[r][c] == 1:
                    pygame.draw.rect(screen, CYAN, (c*CELL, r*CELL, CELL, CELL), 2)
                elif mapa[r][c] == 2:
                    pygame.draw.rect(screen, AMARILLO, (c*CELL, r*CELL, CELL, CELL), 4)

        pygame.draw.rect(screen, ROJO, (pos[1]*CELL + 5, pos[0]*CELL + 5, CELL-10, CELL-10))
        mostrar_texto(f"Nivel {num_nivel + 1}", 35, VERDE, 48)
        mostrar_texto(f"Fila {pos[0]}  Col {pos[1]}", 100, BLANCO, 42)

        if ganado:
            mostrar_texto("¡NIVEL COMPLETADO!", 180, VERDE, 45)

        pygame.display.flip()

        dr = dc = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP): dr = -1
                elif event.key in (pygame.K_s, pygame.K_DOWN): dr = 1
                elif event.key in (pygame.K_a, pygame.K_LEFT): dc = -1
                elif event.key in (pygame.K_d, pygame.K_RIGHT): dc = 1

        if (dr != 0 or dc != 0) and not ganado:
            nr, nc = pos[0] + dr, pos[1] + dc
            if 0 <= nr < TAM and 0 <= nc < TAM:
                if mapa[nr][nc] == 1:
                    if sfx_hit: canal_efectos.play(sfx_hit)
                elif mapa[nr][nc] == 2:
                    if sfx_ganar: canal_efectos.play(sfx_ganar)
                    ganado = True
                    tiempo_ganado = time.time()
                else:
                    pos = [nr, nc]
                    if sfx_paso:
                        canal_pasos.stop()
                        canal_pasos.play(sfx_paso)

        if ganado and time.time() - tiempo_ganado > 3:
            jugando = False

        clock.tick(30)

print("¡Juego completado!")
pygame.quit()
