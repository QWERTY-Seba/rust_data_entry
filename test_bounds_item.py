import cv2
import numpy as np

# Rutas de las imágenes
item_path = r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items\scrap.png"
hud_path = "ingame.png"

# Cargar imágenes
item = cv2.imread(item_path, cv2.IMREAD_UNCHANGED)
hud = cv2.imread(hud_path)

# Escalar item al 11%
scale = 0.11
new_size = (int(item.shape[1] * scale), int(item.shape[0] * scale))
item_scaled = cv2.resize(item, new_size, interpolation=cv2.INTER_AREA)

# Recortar el centro 50% (25% desde cada borde)
h, w = item_scaled.shape[:2]
x1, y1 = int(0.25 * w), int(0.25 * h)
x2, y2 = int(0.75 * w), int(0.75 * h)
item_crop = item_scaled[y1:y2, x1:x2]

debug_pic = cv2.resize(item_crop.copy(), None, fx= 10, fy=10, interpolation=cv2.INTER_NEAREST)
cv2.imshow("MiVentana", debug_pic)
cv2.waitKey(0)

# Extraer solo RGB si hay alfa
if item_crop.shape[2] == 4:
    item_rgb = item_crop[:, :, :3]
else:
    item_rgb = item_crop

# Template matching para encontrar la posición exacta
result = cv2.matchTemplate(hud, item_rgb, cv2.TM_CCOEFF_NORMED)
_, max_val, _, max_loc = cv2.minMaxLoc(result)

top_left = max_loc
h_item, w_item = item_rgb.shape[:2]
bottom_right = (top_left[0] + w_item, top_left[1] + h_item)

# Imprimir bounds exactos
bounds_xywh = (top_left[0], top_left[1], w_item, h_item)
bounds_points = (top_left, bottom_right)

print("Bounds (x, y, w, h):", bounds_xywh)
print("Bounds ((x1,y1),(x2,y2)):", bounds_points)

# Opcional: mostrar resultado para verificar visualmente
hud_overlay = hud.copy()
cv2.rectangle(hud_overlay, top_left, bottom_right, (0, 255, 0), 2)
cv2.imshow("Aligned Bounds", hud_overlay)
cv2.waitKey(0)
cv2.destroyAllWindows()
