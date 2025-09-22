import mss
import numpy as np
from detectar_inventario import detectar_inventario
from data_entry import extraer_imagenes_numero_item
from TEST_SVM import DigitClassifierSVM
import cv2
import os

data_dir = r"G:\ExtensionChrome\RUSTAUTO\data entry\recortes_texto"

clf = DigitClassifierSVM(data_dir)

di = detectar_inventario()

def capturar_pantalla():
    with mss.mss() as sct:
        bbox = {"top": 0, "left": 0, "width": 2560, "height": 1080}
        img = np.array(sct.grab(bbox))
        return img[:, :, :3]
    

img = cv2.imread(r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_5.png")#capturar_pantalla()

res, idx, ( x, y) = di.loot_abierto(img)
#TALVEZ MOVER ESTO AL DETECTAR INVENTARIO Y QUE TOME UN CALLBACK PARA SABER QUE HACER CUANDO TERMINAN
CANTIDAD_MAXIMA_FILAS = 7
CANTIDAD_MAXIMA_COLUMNAS = 6

for i in range(idx, CANTIDAD_MAXIMA_FILAS):
    for e in range(CANTIDAD_MAXIMA_COLUMNAS):
        res, item  = extraer_imagenes_numero_item(img, i, e )
        if len(res) == 0 and len(item.keys()) == 0:
            #print("res vacio")
            continue

        res_prediccion = ''.join([str(clf.predict(c)) for c in res])
        res_prediccion = -1 if res_prediccion == '' else int(res_prediccion)
        item["index"] = (e, i)
        item["comunity"] = False
        item["cantidad"] = res_prediccion
        print(item)
        #cantidad = int(res_prediccion)
        #print(res_prediccion)




