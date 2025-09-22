import numpy as np

"""
ESTA CLASE NO ES TOLERABLE A CAMBIOS, UI SIZE 0.77


"""
class detectar_inventario:
    def __init__(self):
        self.BLANCO_PURO = np.array([215, 215, 215])
        self.UMBRAL = 20  # Tolerancia por canal
        
        self.const_firma_loot = [1, 2, 12, 13, 20, 21, 22, 26, 27, 34, 35, 36, 43, 44, 45]
        self.const_firma_inventario = [1, 2, 3, 8, 9, 12, 16, 17, 23, 24, 28, 29, 35, 36, 37, 38, 39, 40, 41, 46, 47, 48, 51, 54, 55, 56, 64, 65, 73, 74, 81, 82, 87, 
        88, 89, 90, 91, 92, 93, 94, 102, 103, 104, 105]
        
        self.posiciones_text_loot = [(1503, 396), (1503, 467), (1503, 539), (1503, 610), (1503, 682), (1503, 754), (1503, 825)]
        self.ancho_texto_Loot = 51
        
        self.posicion_letra_inventario = [(1052,668)]
        self.ancho_texto_inventario = 110
        
        self.alto_texto = 17
        # posiciones = [(pos_x - offset_izquierda_texto_Loot,
        #        pos_y - offset_vertical_texto_Loot + ( row * icon_h) +  sum(espaciados_filas[:row])) for row in range(rows)]


    def extraer_indices_blancos(self, crop, alto_texto):
        fila_central = crop[alto_texto // 2]  # 1D horizontal: shape (ancho, 3)
        resultado = []

        for i, pixel in enumerate(fila_central):
            if np.all(np.abs(pixel - self.BLANCO_PURO) <= self.UMBRAL):
                resultado.append(i)

        return resultado

    def left_join_fuzzy(self, base, comparada):

        comparada_sin_match = base.copy()

        for a in base:
            for b in comparada:
                if a == b:
                    comparada_sin_match.remove(b)
                    break  # solo se empareja una vez

        return comparada_sin_match

    def detectar_loot(self, img, firma_referencia, posiciones, alto_texto, ancho_texto):
        #ASEGURARSE DE DEVOLVER SI ESTA O NO Y POSICION
        for idx, (x, y) in enumerate(posiciones):
            crop = img[y:y+alto_texto, x:x+ancho_texto]

            if crop.shape[:2] != (alto_texto, ancho_texto):
                continue

            firma = self.extraer_indices_blancos(crop, alto_texto)
            
            res = self.left_join_fuzzy(firma_referencia, firma)
            if len(res) <= round(len(firma_referencia) * 0.3, 0):
                return True, idx, (x, y)

        return False, None, (None, None)


    def inventario_abierto(self, img):
        res = self.detectar_loot(img, self.const_firma_inventario, self.posicion_letra_inventario, self.alto_texto, self.ancho_texto_inventario)
        return res[0] 
        

    def loot_abierto(self, img):
        res_inv, idx,  (xi, yi) = self.detectar_loot(img, self.const_firma_inventario, self.posicion_letra_inventario, self.alto_texto, self.ancho_texto_inventario)
        res_loot, idx, (x, y) = self.detectar_loot(img, self.const_firma_loot, self.posiciones_text_loot, self.alto_texto, self.ancho_texto_inventario)
        
        if res_inv == False:
            return False, None

        return res_loot, idx, (x, y)
    


