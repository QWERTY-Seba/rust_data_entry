import os
import shutil
from PIL import Image, ImageOps, ImageFilter, ImageStat
import imagehash
import numpy as np
import pytesseract
import cv2
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

ESCALA_UI = 0.77
# Configuración
cols = 6
rows = 7
icon_w = 67
icon_h = 67

offset_vertical_letras_cantidad_item = 48
altura_numero = 15
ancho_individual_numero = 7

espacio_derecho_a_borrar = 3
espacio_izquierdo_a_borrar = 5

offset_vertical_texto_Loot = 59 
offset_izquierda_texto_Loot = 6

dimensiones_texto_identificador = (200, 17)
offset_vertical_texto_identificador = 28


# x12 40
# y
posicion_coma = 30#DERECHA IZQUIERDA
ancho_coma = 5

#ARRIBA ABAJO IZQUIERDA DERECHA
#PARECE QUE ESTO TAMBIEN AFECTA AL TONO  DE LAS LETRAS
espaciados_columnas = [5,5,4,5,5,4]
espaciados_filas = [5,4,5,4,5,5,4]

debug = False
debug_folder = "icon_debug"

# Limpieza carpeta debug
if os.path.exists(debug_folder):
    shutil.rmtree(debug_folder)
os.makedirs(debug_folder)
# Crear la ventana con nombre y permitir redimensionar
cv2.namedWindow("MiVentana", cv2.WINDOW_AUTOSIZE)

# Establecer tamaño deseado (ancho, alto)
cv2.resizeWindow("MiVentana", 640, 480)

# Establecer posición en pantalla (x, y)
cv2.moveWindow("MiVentana", 100, 100)

#MOVER ESTO A JSON
pruebas = [{
        #LA RESPUESTA CORRESPONDE AL 7 no AL 3
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_1.png",
    "res_esperada" : [
        ["59","646","815","50690","632","499"],
        ["70397","9123","9991","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },{
        "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_2.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","6","15","12","2","2"],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    {
        "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_3.png",
    "res_esperada" : [
        ["5620","7521","5275","8737","14","748"],
        ["592","99","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    {
        "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_4.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","22980","2472","23","193","272"],
        ["20603","2050","2271","228","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    {
        "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_5.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","12","39","332320"],
        ["9","12","33025","2","5","2812"],
        ["3413","14520","4225","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    {
        "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_6.png",
    "res_esperada" : [
        ["","","","","",""],
        ["22","1509","24","26","180927","26"],
        ["25","29","","167","16335","8"],
        ["378","160539","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    
    {
    #LA RESPUESTA CORRESPONDE AL 7 no AL 3
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_7.png",
    "res_esperada" : [
        ["","","","","",""],
        ["3","","","29","84340","9"],
        ["77","6","48192","","4556",""],
        ["78","3166","29700","2434","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 

    },
    # {
    # "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_8.png",
    # "res_esperada" : [
    #     ["9346","613123","7858496","652712","974070","1403"],
    #     ["2","78215","76246","816","",""],        
    #     ["","","","","",""],       
    #     ["","","","","",""],
    #     ["","","","","",""],
    #     ["","","","","",""],
    #     ["","","","","",""],
    #     ] 
    # },
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_9.png",
    "res_esperada" : [
        ["451490","1769","29089","40775","3050","395179"],       
        ["471926","327047","","","456",""],       
        ["","","","","",""],       
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_10.png",
    "res_esperada" : [
        ["19","10","2","2","3",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],
        ] 
    },
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_11.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["24910","25198","2562","1922","625","45695"],
        ["5799","3090","16813","39128","961","2923"],
        ["59972","183322","8297","","",""],
        ] 
    },
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_12.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["67","8","358","19","10","304"],
        ["35","113","5","10","987","25"],       
        ["485","5","","","",""],
        ] 
    },
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_13.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["957","2138","11","10","133",""],
        ["","","","","",""],       
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_14.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["29","9","9","9","19","220"],
        ["3","16","22","3","372","8"],       
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_15.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["752","20298","682","2461","15874","13738"],
        ["344","2109","266","3089","1862","9882"],       
        ["257","42231","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_16.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["3919","85","308","4","43","3"],
        ["5","26","6","400","12","9"],       
        ["318","20","246","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_17.png",
    "res_esperada" : [
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["5","123","8","350","366","18"],
        ["18","2","21","384","2089",""],       
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_18.png",
    "res_esperada" : [
        ["5","377","3770","488","4163","3"],
        ["43","461","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_19.png",
    "res_esperada" : [
        ["272","1469","215","27069","24","132"],
        ["25651","202","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ] 
    }
    ,
    {
    "path_imagen" : r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_20.png",
    "res_esperada" : [
        ["","","","","",""],
        ["64481","8622","947","","","10"],
        ["56","","747","5","192",""],       
        ["","25","","","",""],
        ["","","","","",""],
        ["","","","","",""],       
        ["","","","","",""],
        ] 
    }
    
]

# Calcular posiciones verticales de cada fila
hashes = []
crops = []  # Para guardar las imágenes procesadas y usarlas luego en comparación

pad_usar = 0# 11 
pos_x = 1504
pos_y = 450

def generar_imagen_validar_espaciados(img_path, i ):
    img = cv2.imread(img_path)
    copy = img.copy()
    for row in range(rows):
        for col in range(cols):
            offset_x = sum(espaciados_columnas[:col])
            offset_y = sum(espaciados_filas[:row])

            x = pos_x + col * icon_w + offset_x
            y = pos_y + row * icon_h + offset_y

            copy[y - 1, x:x+15] = [0,0,255]
            copy[y:y+15, x - 1  ] = [0,0,255]
            
            x_texto = x + espacio_izquierdo_a_borrar
            y_texto = y + offset_vertical_letras_cantidad_item
            
            copy[y_texto,x_texto:x_texto + icon_w - espacio_derecho_a_borrar ] = [255,0,255]
            copy[y_texto:y_texto + altura_numero, x_texto] = [255,0,255]

            cv2.imwrite(f"TESTING_RANGOS_{i}.png", copy)


def detectar_inicio_numero(imagen_bgr, colores_letra_bgr, tolerancia=5):
    h, w = imagen_bgr.shape[:2]
    fila_central = imagen_bgr[altura_centro_x]  # (shape: ancho x 3)


    for x in range(w):
        b, g, r = fila_central[x]

        for (ref_b, ref_g, ref_r) in colores_letra_bgr:
            if (abs(int(b) - ref_b) <= tolerancia and
                abs(int(g) - ref_g) <= tolerancia and
                abs(int(r) - ref_r) <= tolerancia):
                return max(x - 2, 0)  # margen pequeño de seguridad

    return None  # si no encuentra nada


def extraer_numeros(imagen):
    
    # 1. Convertir a escala de grises
    gray = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    
    # 2. Realce local de contraste (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=2, tileGridSize=(2,2))
    realzada = clahe.apply(gray)

    # 3. Binarización adaptativa
    _, binaria = cv2.threshold(realzada, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)

    # 4. Escalar para mejorar OCR
    binaria_big = cv2.resize(binaria, None, fx=3, fy=3, interpolation=cv2.INTER_LINEAR)

    # 5. Suavizado para eliminar puntitos de ruido
    binaria_suavizada = cv2.medianBlur(binaria_big, 3)

    imagen_con_borde = cv2.copyMakeBorder(
        binaria_suavizada, 5, 5, 5, 5,
        borderType=cv2.BORDER_CONSTANT,
        value=[255, 255, 255]  # o [255,255,255] si binarizas en fondo negro
    )

    if debug:
        debug_pic = cv2.resize(imagen_con_borde.copy(), None, fx= 10, fy=10, interpolation=cv2.INTER_NEAREST)
        cv2.imshow("pre", debug_pic)
        cv2.waitKey(0)
    # 6. OCR
    config = '--psm 7 --oem 3 -c tessedit_char_whitelist=0123456789'
    texto = pytesseract.image_to_string(imagen_con_borde, config=config, lang='eng')

    return texto.strip()

def procesar(imagen, res_esperada, idx):
    img = cv2.imread(imagen)
    #crop = img[y + pad_usar:y + icon_h - pad_usar, x + pad_usar:x + icon_w - pad_usar]
    res = []
    for row in range(rows):
        res.append([])
        for col in range(cols):
            if res_esperada[row][col] == "":
                continue
            
            #CAMBIAR ESTO
            lista_numeros = extraer_imagenes_numero_item(img, row, col)
            res_esperada_item = res_esperada[row][col]

            for idx, numero in enumerate(lista_numeros):
                letra_esperada = res_esperada_item[idx]
                
                img_gray = cv2.cvtColor(numero, cv2.COLOR_BGR2GRAY)
                
                cv2.imwrite(fr"G:\ExtensionChrome\RUSTAUTO\data entry\recortes_texto/{letra_esperada}_p{idx+1}_r{row}_c{col}.png", img_gray )

                # debug_pic = cv2.resize(img_gray.copy(), None, fx= 15, fy=15, interpolation=cv2.INTER_NEAREST)

                # cv2.imshow(f"MiVentana", debug_pic)
                # cv2.waitKey(0)
            
            

stack = {
    "44" : [],
    "45" : [],
    "54" : [],
    "55" : []

}
def probar_densidad():
    
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator
    global stack

    for key, st  in stack.items():

        print("CANTIDAD DE IMAGENES EN STACK ", len(st), key)
        stt = np.array(st, dtype=np.float32)

        # Calcular la intensidad media por píxel
        heatmap = np.mean(stt, axis=0)
        #heatmap = np.sum(stt > 0, axis=0)
        fig, ax = plt.subplots()
        im = ax.imshow(heatmap, cmap='hot')
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        def format_coord(x, y):
            col = int(round(x))
            row = int(round(y))
            if 0 <= col < heatmap.shape[1] and 0 <= row < heatmap.shape[0]:
                return f"x={col}, y={row}, val={heatmap[row, col]:.0f}"
            else:
                return f"x={col}, y={row}"

        ax.format_coord = format_coord

        plt.colorbar(im)
        plt.show()

vectores_gris = []
import cv2
import imagehash
from PIL import Image
import numpy as np
import cv2
import numpy as np
from PIL import Image
import imagehash
import json

def imagehash_to_int(h):
    bits = h.hash.flatten()
    return int("".join(["1" if b else "0" for b in bits]), 2)

# --- Cargar base de hashes ---
hashes_array = np.load(r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items\hashes_array.npy", allow_pickle=True)
hashes_array = hashes_array.astype(object)
with open(r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items\items_attr.json", "r", encoding="utf-8") as f:
    data = json.load(f)
    names_list = data["names"]
    attr_list = data["attributes"]

# --- Función para encontrar el item más cercano ---
def find_closest_item(img):
    """
    img: np.ndarray BGR (recorte del icono ingame)
    """
    # Convertir a gris y PIL
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    var = np.var(gray)
    if var < 100:
        return "slot_vacio", {}, None


    pil_img = Image.fromarray(gray)

    # Generar hashes como enteros
    ph = imagehash_to_int(imagehash.phash(pil_img))
    ah = imagehash_to_int(imagehash.average_hash(pil_img))
    dh = imagehash_to_int(imagehash.dhash(pil_img))

    # Calcular distancia Hamming vectorizada
    def hamming(x, y):
        return bin(x ^ y).count("1")

    ph_dist = np.array([hamming(ph, h_ref) for h_ref in hashes_array[:,0]])
    ah_dist = np.array([hamming(ah, h_ref) for h_ref in hashes_array[:,1]])
    dh_dist = np.array([hamming(dh, h_ref) for h_ref in hashes_array[:,2]])
    #print("hashes",ph_dist, ah_dist, dh_dist)
    # Score combinado (pesos ajustables)
    scores = 0.9*ph_dist + 0.05*ah_dist + 0.05*dh_dist

    tst = np.argsort(scores)
    
    # Índice del item más cercano
    idx = np.argmin(scores)
    return names_list[idx], attr_list[idx], scores[idx]

def extraer_imagenes_numero_item(img, row, col) -> list:
    # global stack 
    # global vectores_gris

    #assert(row <= 6 and col <= 5, "fila y columna fuera de rango")
    #MOVER ESTO A PARTES SEPARADAS TALVEZ; PROCESAR 1 ICONO Y EL MAIN ADMINISTRA LOS ICONOS
    offset_x = sum(espaciados_columnas[:col+1])
    offset_y = sum(espaciados_filas[:row+1])

    x = pos_x + col * icon_w + offset_x 
    y = pos_y + row * icon_h + offset_y + int(espaciados_filas[row] == 4)

    recorte_item = img[y+16:y+44 , x+20:x+48]
    name, attr, score = find_closest_item(recorte_item)
   
    # debug_pic = cv2.resize(recorte_item.copy(), None, fx= 10, fy=10, interpolation=cv2.INTER_NEAREST)
    # cv2.imshow("MiVentana", debug_pic)
    # cv2.waitKey(0)
    # res_hashing = comparar_hashes(recorte_item)
    # print(res_hashing)

    
    
    espaciado_vertical = espaciados_filas[row]
    y1_texto = y + offset_vertical_letras_cantidad_item 
    y2_texto = y + offset_vertical_letras_cantidad_item + altura_numero + int(espaciado_vertical == 4)
    x1_texto = x + espacio_izquierdo_a_borrar
    x2_texto = x + icon_w - espacio_derecho_a_borrar

    img_texto = img[y1_texto:y2_texto, x1_texto:x2_texto]

    #RECORTAR PARTE DE ABAJO DE LA IMAGEN PARA SABER SI HAY NUMERO O NO YA QUE PARTE DE ARRIBA PUEDE CHOCAR CON EL ITEM DANDO FALSOS NEGATIVOS
    primero = False
    imagenes = []
    #SUMAR 6 del offset
    for  i in [0, 8,16,24,36,44,52]:

        letra = img_texto[:, i  : i + 6 ]

        pies_de_letra = letra[-5:,:]

        img_gray = cv2.cvtColor(pies_de_letra, cv2.COLOR_BGR2GRAY)
        cantidad_de_grises = np.sum((img_gray>= 140) & (img_gray<= 170))

        if cantidad_de_grises == 0:
            continue
        
        if primero == False: 
            primero = True
            continue
        img_gray_l = cv2.cvtColor(letra, cv2.COLOR_BGR2GRAY)
        imagenes.append(img_gray_l)

    return imagenes, attr

# path = r"G:\ExtensionChrome\RUSTAUTO\data entry\recortes_texto"
# shutil.rmtree(path)
# os.makedirs(path, exist_ok=True)


# for i, prueba in enumerate(pruebas):
#     # if i != 6:
#     #     continue
#     print( f"prueba { prueba['path_imagen'] }")
#     res = []
#     cant_ok = 0
#     try:
#         #generar_imagen_validar_espaciados(prueba["path_imagen"], i)
#         res = procesar(prueba["path_imagen"], prueba["res_esperada"], i)
#     except Exception as e:
#         print("Error en una de las pruebas", prueba["path_imagen"], e)
#         continue
    
    # for e, lista in enumerate(res):
    #     for i, (hash, cantidad) in enumerate(lista):
    #         res_esperada = prueba["res_esperada"][e][i]
    #         if res_esperada == cantidad:
    #             cant_ok += 1   
    #         else:
    #             print(f"'{res_esperada}' '{cantidad}' row {e} col {i} ")
    
    # print(f"{cant_ok} / {7*6}")
        
#probar_densidad()
cv2.destroyAllWindows()





