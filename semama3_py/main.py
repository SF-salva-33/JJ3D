import sys
import sdl2
import sdl2.ext

# --- Configuración global ---
# Definimos el tamaño de la ventana y algunos colores básicos en formato hexadecimal
WIDTH = 800
HEIGHT = 600
WHITE = 0xFFFFFF
RED = 0xFF0000
BLUE = 0x0000FF
# ----------------------------

# --- Lógica de Dibujo ---

def draw_line(pixels, x1, y1, x2, y2, color):
    """
    Dibuja una línea mediante interpolación lineal.
    Calcula la trayectoria más larga entre X e Y para determinar cuántos 
    puntos (pasos) necesitamos pintar para que la línea se vea continua.
    """
    # Calculamos la diferencia de distancia en ambos ejes
    dx = x2 - x1
    dy = y2 - y1
    
    # Usamos el eje con mayor recorrido para definir la cantidad de iteraciones
    steps = max(abs(dx), abs(dy))
    
    # Si los puntos son iguales, no hay nada que dibujar
    if steps == 0: return 

    # Calculamos cuánto debe avanzar la "pluma" en cada paso
    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1
    for _ in range(int(steps) + 1):
        # Solo pintamos si las coordenadas están dentro de los límites de la ventana
        if 0 <= int(x) < WIDTH and 0 <= int(y) < HEIGHT:
            pixels[int(x)][int(y)] = color
        
        # Avanzamos a la siguiente posición decimal
        x += x_inc
        y += y_inc

def draw_square(pixels, x, y, size, color):
    """
    Dibuja un cuadrado simple reutilizando la función de líneas.
    Se define por su esquina superior izquierda y el tamaño de su lado.
    """
    draw_line(pixels, x, y, x + size, y, color)               # Lado superior
    draw_line(pixels, x, y + size, x + size, y + size, color) # Lado inferior
    draw_line(pixels, x, y, x, y + size, color)               # Lado izquierdo
    draw_line(pixels, x + size, y, x + size, y + size, color) # Lado derecho

def draw_triangle(pixels, x1, y1, x2, y2, x3, y3, color):
    """
    Une tres puntos arbitrarios para formar un triángulo (solo el contorno).
    """
    draw_line(pixels, x1, y1, x2, y2, color)
    draw_line(pixels, x2, y2, x3, y3, color)
    draw_line(pixels, x3, y3, x1, y1, color)

# ------------------

def run():
    # Inicializamos el motor de SDL2 y creamos la ventana
    sdl2.ext.init()
    window = sdl2.ext.Window("Figuras con pixels2d", size=(WIDTH, HEIGHT))
    window.show()

    # Accedemos directamente al array de píxeles de la superficie de la ventana
    surface = window.get_surface()
    pixels = sdl2.ext.pixelaccess.pixels2d(surface)

    # --- Renderizado de figuras ---
    
    # 1. Dibujamos un cuadrado azul en la zona superior izquierda
    draw_square(pixels, 100, 100, 150, BLUE)

    # 2. Dibujamos un triángulo rojo centrado
    # Coordenadas: Pico (400,100), Base Izq (300,300), Base Der (500,300)
    draw_triangle(pixels, 400, 100, 300, 300, 500, 300, RED)

    # 3. Un pequeño detalle: cuadrado blanco en la esquina inferior derecha
    draw_square(pixels, 600, 400, 50, WHITE)

    # ----------------------------

    # Bucle principal de la aplicación (Event Loop)
    running = True
    while running:
        for event in sdl2.ext.get_events():
            # Si el usuario cierra la ventana, salimos del bucle
            if event.type == sdl2.SDL_QUIT:
                running = False
                break
        
        # Actualizamos la ventana para mostrar lo que hemos pintado
        window.refresh()

    # Limpieza de recursos al cerrar
    sdl2.ext.quit()
    return 0

if __name__ == "__main__":
    sys.exit(run())