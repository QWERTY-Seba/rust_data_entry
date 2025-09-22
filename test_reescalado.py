import cv2
import numpy as np
from PIL import Image
import imagehash

# Ruta del ítem vanilla
path = r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items\stones.png"

# 1. Cargar la imagen original
img = cv2.imread(path, cv2.IMREAD_UNCHANGED)

# 2. Escalar a ~11% (512 * 0.11 ≈ 56)
scaled = cv2.resize(img, (0,0), fx=0.11, fy=0.11, interpolation=cv2.INTER_AREA)

# 3. Recortar parte inferior (simulemos 15%)
crop_h = int(scaled.shape[0] * 0.83)  
cropped = scaled[:crop_h, :, :]

# 4. Aplicar suavizado

# --- Hashes ---

# Convertir a PIL para imagehash
pil_img = Image.fromarray(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))

# Hash perceptual (pHash)
phash = imagehash.phash(pil_img)

# Hash promedio (aHash)
ahash = imagehash.average_hash(pil_img)

# Hash de color (para reforzar identidad)
chash = imagehash.colorhash(pil_img)

print("Hashes del ítem stones:")
print("pHash:", phash)
print("aHash:", ahash)
print("cHash:", chash)

# Opcional: guardar preview transformado
cv2.imwrite("stones_ingame_sim.png", blurred)
