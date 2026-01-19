import sys
import sdl2
import sdl2.ext

# --- Constantes ---
RED_COLOR = 0xFF0000   # Rojo
BLACK_COLOR = 0x000000 # Negro (aunque por defecto la surface suele ser negra)
WIDTH = 800
HEIGHT = 600
# ------------------

def run():
    # 1. Inicializar
    sdl2.ext.init()
    
    # Crear la ventana
    window = sdl2.ext.Window("Línea con pixels2d (Surface)", size=(WIDTH, HEIGHT))
    window.show()

    # --- CAMBIO DE SINTAXIS (Basado en tu imagen) ---
    
    # En lugar de crear un 'Renderer', obtenemos la superficie "cruda" de la ventana
    surface = window.get_surface()

    # 'pixels2d' convierte esa superficie en una matriz (array) manipulable
    # Sintaxis: pixels[x][y] = color
    pixels = sdl2.ext.pixelaccess.pixels2d(surface)

    # LÓGICA MATEMÁTICA:
    # Como estamos manipulando píxeles individuales (no hay función draw_line aquí),
    # debemos calcular nosotros mismos la posición de cada punto rojo.
    
    # Vamos a recorrer todo el ancho de la pantalla (X de 0 a 800)
    for x in range(WIDTH):
        # Calculamos la Y para hacer una diagonal.
        # Queremos ir de Abajo-Izquierda (Y=600) a Arriba-Derecha (Y=0)
        # Fórmula: y = Alto - (proporción de avance)
        
        # Ejemplo: Si vamos por la mitad del ancho, la altura debe ser la mitad.
        y = int(HEIGHT - 1 - (x * (HEIGHT / WIDTH)))

        # Verificamos que 'y' esté dentro de la pantalla para evitar errores
        if 0 <= y < HEIGHT:
            # AQUÍ ESTÁ LA SINTAXIS DE LA IMAGEN:
            # Accedemos directo al pixel y le cambiamos el color
            pixels[x][y] = RED_COLOR

    # --- FIN DE LA LÓGICA DE DIBUJO ---

    running = True
    while running:
        for event in sdl2.ext.get_events():
            if event.type == sdl2.SDL_QUIT:
                running = False
                break
        
        # IMPORTANTE: 
        # Al trabajar con surfaces (pixels2d), necesitamos refrescar la ventana 
        # explícitamente para que los cambios en la memoria se vean en pantalla.
        window.refresh()

    sdl2.ext.quit()
    return 0

if __name__ == "__main__":
    sys.exit(run())