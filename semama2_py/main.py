import sys
import sdl2
import sdl2.ext

# --- Configuración Visual ---
# Definimos el lienzo de 800x600 para trabajar
WIDTH = 800
HEIGHT = 600

# Paleta de colores en formato Hexadecimal (0xRRGGBB)
# Usamos nombres descriptivos para saber qué estamos pintando en cada paso
COLOR_FONDO = 0x000000     # Negro (Fondo)
COLOR_HORIZ = 0x00FF00     # Verde para la recta horizontal
COLOR_VERT  = 0x0000FF     # Azul para la recta vertical
COLOR_DIAG1 = 0xFF0000     # Rojo para la diagonal principal
COLOR_FUNC  = 0xFFFF00     # Amarillo para la función lineal matemática

def run():
    # 1. Preparación del entorno SDL2
    sdl2.ext.init()
    
    # Creamos la ventana principal. Usamos pixels2d para manipular la imagen a bajo nivel.
    window = sdl2.ext.Window("Gráficos Lineales con pixels2d", size=(WIDTH, HEIGHT))
    window.show()

    # 2. Acceso directo a la memoria de video
    # Obtenemos la superficie y mapeamos sus píxeles a un array 2D para poder "pintar" por coordenadas.
    surface = window.get_surface()
    pixels = sdl2.ext.pixelaccess.pixels2d(surface)

    
    # SECCIÓN 1: LÍNEAS RECTAS BÁSICAS (EJES)
    # ---------------------------------------------------------
    
    # Dibujamos una Línea Horizontal: mantenemos 'Y' fija y recorremos todo el ancho 'X'.
    y_fija = 100 
    for x in range(WIDTH):
        pixels[x][y_fija] = COLOR_HORIZ

    # Dibujamos una Línea Vertical: mantenemos 'X' fija y recorremos todo el alto 'Y'.
    # La colocamos justo a la mitad de la pantalla (400).
    x_fija = 400 
    for y in range(HEIGHT):
        pixels[x_fija][y] = COLOR_VERT

    # SECCIÓN 2: GEOMETRÍA Y FUNCIONES MATEMÁTICAS
    # ---------------------------------------------------------

    # Dibujamos una Diagonal Simple (y = x)
    # En esta lógica, ambos ejes avanzan a la par, creando un ángulo de 45 grados.
    for x in range(WIDTH):
        y = x 
        # Importante: Siempre validamos que 'y' no se salga del alto de la ventana 
        # para evitar errores de memoria (IndexError).
        if 0 <= y < HEIGHT:
            pixels[x][y] = COLOR_DIAG1

    # Dibujamos una Función Lineal mediante la ecuación: y = mx + b
    # m: es la pendiente (qué tan inclinada está).
    # b: es el intercepto (dónde empieza en el eje vertical).
    
    m = 0.5   # Pendiente suave: por cada 2 píxeles que avanza en X, baja 1 en Y.
    b = 200   # La línea comenzará 200 píxeles abajo desde el borde superior.

    for x in range(WIDTH):
        # Aplicamos la fórmula. Convertimos a int() porque los índices de píxeles deben ser enteros.
        y = int((m * x) + b)

        # Validación crítica: pixels2d fallará si intentamos escribir fuera de los límites de la ventana.
        if 0 <= y < HEIGHT:
            pixels[x][y] = COLOR_FUNC

    
    # CONCLUSIÓN DEL RENDERIZADO
    # ---------------------------------------------------------

    # Bucle principal para mantener la ventana abierta y procesar el cierre
    running = True
    while running:
        for event in sdl2.ext.get_events():
            if event.type == sdl2.SDL_QUIT:
                running = False
                break
        
        # Es necesario refrescar la ventana para que los cambios en el buffer de píxeles se vean en pantalla.
        window.refresh()

    sdl2.ext.quit()
    return 0

if __name__ == "__main__":
    sys.exit(run())