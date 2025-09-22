import os
import cv2
import joblib
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import classification_report, accuracy_score


class DigitClassifierSVM:
    def __init__(self, data_dir, model_path="digit_svm.pkl", img_w=6, img_h=15):
        self.data_dir = data_dir
        self.model_path = model_path
        self.img_w = img_w
        self.img_h = img_h
        self.svm = None

        if os.path.exists(self.model_path):
            print(f"Cargando modelo desde {self.model_path}...")
            self.svm = joblib.load(self.model_path)
        else:
            print("No se encontró un modelo, entrenando uno nuevo...")
            self.train_and_save()

    def load_dataset(self):
        X, y = [], []
        for fname in os.listdir(self.data_dir):
            if not fname.lower().endswith((".png", ".jpg", ".jpeg")):
                continue
            try:
                label = int(fname[0])  # primer caracter del nombre = etiqueta
            except ValueError:
                continue

            path = os.path.join(self.data_dir, fname)
            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue

            # Redimensionar
            img_resized = cv2.resize(img, (self.img_w, self.img_h), interpolation=cv2.INTER_AREA)
            img_norm = img_resized.astype("float32") / 255.0
            X.append(img_norm.flatten())
            y.append(label)

        return np.array(X), np.array(y)

    def train_and_save(self):
        X, y = self.load_dataset()
        print(f"Dataset cargado: {X.shape[0]} imágenes ({self.img_w}x{self.img_h}), {X.shape[1]} features.")

        # Train/test split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Entrenar SVM
        self.svm = SVC(kernel="linear", probability=False)
        self.svm.fit(X_train, y_train)

        # Evaluar
        y_pred = self.svm.predict(X_test)
        print("Accuracy en test:", accuracy_score(y_test, y_pred))
        print(classification_report(y_test, y_pred))

        # Guardar modelo
        joblib.dump(self.svm, self.model_path)
        print(f"Modelo guardado en {self.model_path}")

    def predict(self, img):
        """ Recibe una imagen (cv2 o numpy), la procesa y devuelve la predicción """
        if img is None:
            raise ValueError("Imagen no válida")

        img_resized = cv2.resize(img, (self.img_w, self.img_h), interpolation=cv2.INTER_AREA)
        img_norm = img_resized.astype("float32") / 255.0
        features = img_norm.flatten().reshape(1, -1)

        return self.svm.predict(features)[0]


