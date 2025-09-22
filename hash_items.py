import os
import cv2
import json
import numpy as np
from PIL import Image
import imagehash



#AGREGAR PARAMETRO DE  COMUNITY O NO PARA SABER QUE CARPETA ABRIR AL RECUPERAR LOS ICONOS

def imagehash_to_int(h):
    """Convierte un ImageHash (phash, ahash, dhash) a entero."""
    bits = h.hash.flatten()  # array de bool
    return int("".join(["1" if b else "0" for b in bits]), 2)

# Ruta de los items vanilla
base_path = r"I:\SteamLibrary\steamapps\common\Rust\Bundles\items"

hashes_list = []
attr_list = []
names_list = []

for file in os.listdir(base_path):
    if not file.lower().endswith(".png"):
        continue
    try:
        name = os.path.splitext(file)[0]
        img_path = os.path.join(base_path, file)
        img = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
        if img is None:
            continue

        # Escalar al tamaño in-game (~11%)
        scaled = cv2.resize(img, (0, 0), fx=0.11, fy=0.11, interpolation=cv2.INTER_AREA)

        # Convertir a gris y a PIL
        gray = cv2.cvtColor(scaled, cv2.COLOR_BGR2GRAY)
        pil_img = Image.fromarray(gray)

        # Recortar centro 50%
        w, h = pil_img.size
        crop_box = (int(0.25*w), int(0.25*h), int(0.75*w), int(0.75*h))
        pil_crop = pil_img.crop(crop_box)

        # Generar hashes y convertir a enteros
        ph = imagehash_to_int(imagehash.phash(pil_crop))
        ah = imagehash_to_int(imagehash.average_hash(pil_crop))
        dh = imagehash_to_int(imagehash.dhash(pil_crop))

        hashes_list.append([ph, ah, dh])
        names_list.append(name)

        # Cargar atributos desde JSON
        json_path = os.path.join(base_path, f"{name}.json")
        attr = {}
        if os.path.exists(json_path):
            with open(json_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                attr["itemid"] = data.get("itemid")
                attr["shortname"] = data.get("shortname")
                attr["category"] = data.get("Category")
        attr_list.append(attr)

    except Exception as e:
        raise e
        print(f"Error procesando {file}: {e}")

# Convertir hashes a NumPy array (uint64) para queries vectorizadas
hashes_array = np.array(hashes_list, dtype=np.uint64)

# Guardar base
np.save(os.path.join(base_path, "hashes_array.npy"), hashes_array)
with open(os.path.join(base_path, "items_attr.json"), "w", encoding="utf-8") as f:
    json.dump({"names": names_list, "attributes": attr_list}, f, indent=4, ensure_ascii=False)

print("✅ Base de datos de hashes generada correctamente.")
