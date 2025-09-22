import cv2
import os 

path_carpeta = r"G:\ExtensionChrome\RUSTAUTO\data entry\recortes_texto"
path_imagenes = os.listdir(path_carpeta)
cv2.namedWindow("MiVentana", cv2.WINDOW_AUTOSIZE)

# Establecer tamaño deseado (ancho, alto)
cv2.resizeWindow("MiVentana", 20, 40)

# Establecer posición en pantalla (x, y)
cv2.moveWindow("MiVentana", 400, 400)


for path  in path_imagenes:
    fullpath = os.path.join(path_carpeta, path )
    img = cv2.imread(fullpath)
    img = cv2.resize(img, None, fx=10, fy=10, interpolation= cv2.INTER_NEAREST)
    
    cv2.imshow("MiVentana", img)
    cv2.waitKey(0)
