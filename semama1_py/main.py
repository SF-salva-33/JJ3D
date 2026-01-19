import sys
import sdl2
import sdl2.ext

# --- Constantes ---
RED_COLOR = 0xFF0000   # Rojo
BLACK_COLOR = 0x000000 # Negro
WIDTH = 800
HEIGHT = 600
# ------------------

def run():
    # 1. Inicializar
    sdl2.ext.init()

    # 2. Crear la ventana
    window = sdl2.ext.Window("Línea con pixels2d (Surface)", size=(WIDTH, HEIGHT))
    window.show()

    # 3. Obtener la superficie y la matriz de píxeles
    surface = window.get_surface()
    # 'pixels2d' convierte la superficie en una matriz (requiere numpy)
    pixels = sdl2.ext.pixelaccess.pixels2d(surface)

    # 4. LÓGICA DE DIBUJO (Diagonal de abajo-izq a arriba-der)
    for x in range(WIDTH):
        # Calculamos la Y proporcionalmente
        y = int(HEIGHT - 1 - (x * (HEIGHT / WIDTH)))
        
        # Verificamos límites y pintamos el píxel
        if 0 <= y < HEIGHT:
            pixels[x][y] = RED_COLOR

    # 5. Bucle Principal
    running = True
    while running:
        for event in sdl2.ext.get_events():
            if event.type == sdl2.SDL_QUIT:
                running = False
                break
        
        # IMPORTANTE: Refrescar la ventana para ver los cambios en pixels2d
        window.refresh()

    sdl2.ext.quit()
    return 0

if __name__ == "__main__":
    sys.exit(run())
