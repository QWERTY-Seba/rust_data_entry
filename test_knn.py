import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, accuracy_score

# Ruta de las imágenes
ruta = r"G:\ExtensionChrome\RUSTAUTO\data entry\recortes_texto"

imagenes = []
etiquetas = []

# Recorrer carpeta
for archivo in os.listdir(ruta):
    if archivo.lower().endswith(('.png', '.jpg', '.jpeg')):
        etiqueta = archivo[0]  # Primer carácter del nombre (número)
        
        try:
            etiqueta = int(etiqueta)
        except ValueError:
            continue  # Si no es número, saltar
            
        path_img = os.path.join(ruta, archivo)
        
        # Leer imagen en escala de grises
        img = cv2.imread(path_img, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue

        # Normalizar tamaño (por ejemplo 28x28)
        img = cv2.resize(img, (28, 14))
        img = cv2.copyMakeBorder(img, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)
        # Convertir a vector 1D
        img_flat = img.flatten()
        
        imagenes.append(img_flat)
        etiquetas.append(etiqueta)

# Convertir a arrays de numpy
X = np.array(imagenes)
y = np.array(etiquetas)

# Dividir en train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Crear y entrenar KNN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Predicciones
y_pred = knn.predict(X_test)

# Resultados
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))


import time
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
# Ejemplo con SVM
start = time.time()
for i in range(10000):  # repetir muchas veces
    _ = knn.predict([X_test[0]])  # predicción sobre una muestra
end = time.time()

print("Tiempo total (SVM):", end - start, "segundos")
print("Tiempo promedio por predicción (SVM):", (end - start) / 10000, "segundos")
