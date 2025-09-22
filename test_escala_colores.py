
espaciados_columnas = [5,5,4,5,5,4]
espaciados_filas = [5,4,5,4,5,5,4]
pos_x = 1504
pos_y = 450
icon_w = 67
icon_h = 67
from PIL import Image
import imagehash

import cv2
import numpy as np

def compute_histogram_img(img, size=(256, 200)):
    """
    Genera una imagen del histograma RGB para una imagen dada.
    """
    hist_img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]  # BGR en OpenCV
    
    for i, col in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        cv2.normalize(hist, hist, alpha=0, beta=size[1], norm_type=cv2.NORM_MINMAX)
        hist = hist.flatten()
        
        for x in range(1, 256):
            cv2.line(
                hist_img,
                (x-1, size[1] - int(hist[x-1])),
                (x, size[1] - int(hist[x])),
                col,
                1
            )
    
    return hist_img



def a(img, col, row):
    offset_x = sum(espaciados_columnas[:col+1])
    offset_y = sum(espaciados_filas[:row+1])

    x = pos_x + col * icon_w + offset_x 
    y = pos_y + row * icon_h + offset_y + int(espaciados_filas[row] == 4)

    return img[y+16:y+44 , x+20:x+48]


p = r"G:\ExtensionChrome\RUSTAUTO\data entry\inventario_full_pantalla_"
r = [(0,3) , None, (0,2), (3,1), (1,5), (3,1)]
im = []
his = []
import cv2
e = 0
for i in r:
    e+=1
    if i is None:
        continue
    
    
    img = cv2.imread(p + str(e) + ".png")
    res = a(img, i[1], i[0])
    
    h = compute_histogram_img(res)
    his.append(h)


    img_gray = cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)

    


    pil_img = Image.fromarray(img_gray)

    phash = imagehash.phash(pil_img)
    ahash = imagehash.average_hash(pil_img)
    dhash = imagehash.dhash(pil_img)
    print(phash, ahash, dhash)
    debug_pic = cv2.resize(res.copy(), None, fx= 10, fy=10, interpolation=cv2.INTER_NEAREST)
    print(debug_pic.shape)
    im.append(debug_pic)



pic = cv2.hconcat(his)
pic2 = cv2.hconcat(im)

cv2.imshow("a", pic)
#cv2.imshow("MiVentana", pic2)
cv2.waitKey(0)
