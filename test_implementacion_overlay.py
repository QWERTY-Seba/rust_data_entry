import cv2
import numpy as np
import os
import cv2
import numpy as np
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt
posiciones = {'00' : [0,0],'01' : [72,0],'02' : [144,0],'03' : [215,0],'04' : [287,0],'05' : [359,0],'10' : [0,72],'11' : [72,72],'12' : [144,72],'13' : [215,72],'14' : [287,72],'15' : [359,72],'20' : [0,143],'21' : [72,143],'22' : [144,143],'23' : [215,143],'24' : [287,143],'25' : [359,143],'30' : [0,215],'31' : [72,215],'32' : [144,215],'33' : [215,215],'34' : [287,215],'35' : [359,215],'40' : [0,286],'41' : [72,286],'42' : [144,286],'43' : [215,286],'44' : [287,286],'45' : [359,286],'50' : [0,358],'51' : [72,358],'52' : [144,358],'53' : [215,358],'54' : [287,358],'55' : [359,358],'60' : [0,430],'61' : [72,430],'62' : [144,430],'63' : [215,430],'64' : [287,430],'65' : [359,430]}
colores = {"Component" : [180,180,180,255], "Medical" : [0,255,0,255], "Resources" : [0,255,255,255]}

def crear_imagen_con_transparencia(items):

    """
    Crea una imagen de CV2 con transparencia.
    Toma una lista de diccionarios, cada uno con información sobre un ítem.
    """
    
    # La imagen tendrá un tamaño fijo de 160x160 para este ejemplo.
    # El cuarto canal 'alpha' maneja la transparencia.
    img_vacia = np.zeros((1000, 800, 4), dtype=np.uint8)

    # El directorio base para las imágenes de la comunidad
    # El directorio base para las imágenes de los desarrolladores del juego
    directorio_comunidad = r"I:\SteamLibrary\steamapps\workshop\content\252490"
    directorio_desarrollador = r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items"

    for item in items:
        # Se verifica si es un ítem de la comunidad o un ítem de los desarrolladores
        directorio_base = directorio_comunidad if item.get('comunity') else directorio_desarrollador
        
        # Se construye el nombre del archivo
        nombre_archivo = f"{item.get('shortname')}.png"
        ruta_completa = os.path.join(directorio_base, nombre_archivo)
        
        # Se intenta cargar la imagen. Si hay un error, se omite el ítem y se continúa con el siguiente.
        try:
            imagen = cv2.imread(ruta_completa, cv2.IMREAD_UNCHANGED)
            if imagen is None:
                print(f"Advertencia: No se pudo cargar la imagen de {ruta_completa}")
                continue
        except Exception as e:
            print(f"Error al cargar la imagen {ruta_completa}: {e}")
            continue

        # Se redimensiona la imagen a 20x20 píxeles.
        imagen_redimensionada = cv2.resize(imagen, (20, 20), interpolation=cv2.INTER_AREA)

        # Se obtienen las coordenadas 'index' del diccionario para colocar la imagen.
        y, x = item.get('index')
        # Se determina el lugar donde se va a colocar la imagen en la imagen de fondo.
        # Se multiplican las coordenadas por el tamaño de la imagen, que es de 20x20 píxeles.
        y_pos, x_pos = posiciones.get(f'{y}{x}')

        # Se superpone la imagen redimensionada en la imagen de fondo.
        # Es necesario manejar el canal alfa, el cual define la opacidad de la imagen.
        # Este código usa el canal alfa de la imagen redimensionada para superponer la imagen correctamente.

        color = colores.get(item.get('category'))
        if color is None:
            color = [0,0,0,255]    

        # Se copia la imagen redimensionada sobre el fondo.
        # Es necesario manejar el canal alfa para la superposición.
        # Este código usa el canal alfa de la imagen redimensionada para superponer la imagen correctamente.
        img_vacia[y_pos:y_pos + 20, x_pos:x_pos + 67] = color

        # Paso 2: Superpone la imagen sin su transparencia
        # La imagen original tiene un canal alfa. Para que no sea transparente,
        # simplemente copia los primeros 3 canales (RGB) de la imagen redimensionada
        # sobre la región que has pintado. La transparencia original se ignora.
        img_vacia[y_pos:y_pos + 20, x_pos:x_pos + 20, :3] = imagen_redimensionada[:, :, :3]

        # Paso 3: Asegúrate de que el canal alfa del fondo sea 255 (opaco)
        # Esto es crucial para que el fondo pintado se muestre completamente.
        img_vacia[y_pos:y_pos + 20, x_pos:x_pos + 67, 3] = 255

        cantidad = item.get('cantidad', 0) 
        texto_cantidad = str(cantidad)

        # Define la posición del texto. Debes ajustarla para que quede centrada verticalmente.
        # La región para el texto es de 37x30 píxeles, entre x_pos + 30 y x_pos + 67.
        # Puedes calcular el centro de esta región:
        centro_x = x_pos + 20 
        centro_y = y_pos + 16   

        # Define la fuente y el color del texto. El color será en formato BGR.
        # El color es el inverso de tu color de categoría para mayor contraste.
        color_texto = [255 - color[2], 255 - color[1], 255 - color[0]] # BGR (inverso del color RGB de fondo)
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.4
        thickness = 1

        # Dibuja el texto en la imagen
        # cv2.putText() toma (imagen, texto, posición, fuente, escala, color, grosor)
        cv2.putText(
            img_vacia, 
            texto_cantidad, 
            (centro_x, centro_y), 
            font, 
            font_scale, 
            color_texto, 
            thickness,
            cv2.LINE_AA # Para mejor calidad del texto
        )

        # --- Añadir un borde rojo ---
    border_size = 2
    red_color_bgr = [0, 0, 255,255]  # Color rojo en formato BGR
    image_con_borde = cv2.copyMakeBorder(
        img_vacia,
        top=border_size,
        bottom=border_size,
        left=border_size,
        right=border_size,
        borderType=cv2.BORDER_CONSTANT,
        value=red_color_bgr
    )
        
        
    return image_con_borde
def imprimir_posiciones_con_espaciado():
    """
    Calcula e imprime en la consola las coordenadas (x, y) de cada posición
    en una cuadrícula de 6x7, aplicando espaciados específicos entre las celdas.
    """
    # Definición de las constantes según el problema.
    espaciados_columnas = [5, 5, 4, 5, 5, 4]
    espaciados_filas = [5, 4, 5, 4, 5, 5, 4]
    cols = 6
    rows = 7
    icon_w = 67
    icon_h = 67
    
    # Se imprime un encabezado para la salida
    print("Calculando coordenadas para una cuadrícula de 6x7:")
    print("-" * 50)
    
    # Se itera sobre cada fila y columna para calcular las coordenadas de cada posición
    for row in range(rows):
        for col in range(cols):
            # Se calcula el desplazamiento acumulado para la columna.
            # La suma de los espaciados se realiza hasta la columna actual, pero sin incluir el espaciado de la columna actual.
            offset_x = sum(espaciados_columnas[:col])
            # Se calcula el desplazamiento acumulado para la fila.
            # La suma de los espaciados se realiza hasta la fila actual, pero sin incluir el espaciado de la fila actual.
            offset_y = sum(espaciados_filas[:row])
            
            # Se calcula la coordenada final 'x'
            x = col * icon_w + offset_x
            # Se calcula la coordenada final 'y'
            y = row * icon_h + offset_y
            
            # Se imprime el resultado para cada posición.
            print(f"'{row}{col}' : [{x},{y}]", end=",")

# Se llama a la función para ejecutarla y ver la salida en la consola

# Ejemplo de uso
if __name__ == '__main__':
    lista_items = [
{'itemid': 479292118, 'shortname': 'halloween.lootbag.large', 'category': 'Misc', 'index': (0, 1), 'comunity': False, 'cantidad': -1},
{'itemid': 1397052267, 'shortname': 'supply.signal', 'category': 'Tool', 'index': (1, 1), 'comunity': False, 'cantidad': -1},
{'itemid': 1542290441, 'shortname': 'sign.post.single', 'category': 'Items', 'index': (2, 1), 'comunity': False, 'cantidad': -1},
{'itemid': 1712261904, 'shortname': 'maxhealthtea.pure', 'category': 'Food', 'index': (3, 1), 'comunity': False, 'cantidad': 12},
{'itemid': 1248356124, 'shortname': 'explosive.timed', 'category': 'Tool', 'index': (4, 1), 'comunity': False, 'cantidad': 39},
{'itemid': -932201673, 'shortname': 'scrap', 'category': 'Resources', 'index': (5, 1), 'comunity': False, 'cantidad': 332320},

{'itemid': 609049394, 'shortname': 'battery.small', 'category': 'Resources', 'index': (1, 2), 'comunity': False, 'cantidad': 12},
{'itemid': 317398316, 'shortname': 'metal.refined', 'category': 'Resources', 'index': (2, 2), 'comunity': False, 'cantidad': 33025},

{'itemid': 794356786, 'shortname': 'attire.hide.boots', 'category': 'Attire', 'index': (4, 2), 'comunity': False, 'cantidad': 5},
{'itemid': -1779183908, 'shortname': 'paper', 'category': 'Resources', 'index': (5, 2), 'comunity': False, 'cantidad': 2812},
{'itemid': 1776460938, 'shortname': 'blood', 'category': 'Medical', 'index': (0, 3), 'comunity': False, 'cantidad': 3413},
{'itemid': 1401987718, 'shortname': 'ducttape', 'category': 'Component', 'index': (1, 3), 'comunity': False, 'cantidad': 14520},
{'itemid': -1211166256, 'shortname': 'ammo.rifle', 'category': 'Ammunition', 'index': (2, 3), 'comunity': False, 'cantidad': 4225}
        
        
    ]
    
    #Se llama a la función para crear la imagen.
    image_cv = crear_imagen_con_transparencia(lista_items)
    
    app = QApplication([])
    win = QMainWindow()
    pos_x = 1504
    pos_y = 450
    # Hacer la ventana transparente y sin marco
    win.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
    win.setAttribute(Qt.WA_TranslucentBackground)
    win.move(pos_x, pos_y)
    # --- 3. Convertir la imagen de OpenCV a un formato de PyQt ---
    height, width, channel = image_cv.shape
    bytes_per_line = channel * width
    q_image = QImage(image_cv.data, width, height, bytes_per_line, QImage.Format_ARGB32)
    pixmap = QPixmap.fromImage(q_image)

    # --- 4. Mostrar la imagen en la ventana ---
    label = QLabel()
    label.setPixmap(pixmap)
    win.setCentralWidget(label)
    win.setFixedSize(width, height) # Ajustar tamaño de la ventana a la imagen

    win.show()
    app.exec_()