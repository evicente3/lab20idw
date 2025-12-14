import math

#Versión Python Puro
def normalizar_pura(lista, modo):
    if not lista: return []
    
    resultado = []
    
    if modo == "minmax":
        min_val = min(lista)
        max_val = max(lista)
        rango = max_val - min_val
        if rango == 0: return lista 
        
        for x in lista:
            val = (x - min_val) / rango
            resultado.append(val)
            
    elif modo == "zscore":
        media = sum(lista) / len(lista)
        varianza = sum((x - media) ** 2 for x in lista) / len(lista)
        desviacion = math.sqrt(varianza)
        
        if desviacion == 0: return lista
        
        for x in lista:
            val = (x - media) / desviacion
            resultado.append(val)
            
    elif modo == "unit":
        suma_cuadrados = sum(x ** 2 for x in lista)
        norma = math.sqrt(suma_cuadrados)
        
        if norma == 0: return lista
        
        for x in lista:
            val = x / norma
            resultado.append(val)
    else:
        print("Modo no válido")
        return []
        
    return resultado

#Versión NumPy
numpy_activo = False 
try:
    import numpy as np
    numpy_activo = True
    
    def normalizar_numpy(lista, modo):
        arr = np.array(lista, dtype=float)
        
        if modo == "minmax":
            rango = arr.max() - arr.min()
            if rango == 0: return arr.tolist()
            return ((arr - arr.min()) / rango).tolist()
            
        elif modo == "zscore":
            std_dev = arr.std()
            if std_dev == 0: return arr.tolist()
            return ((arr - arr.mean()) / std_dev).tolist()
            
        elif modo == "unit":
            norma = np.linalg.norm(arr)
            if norma == 0: return arr.tolist()
            return (arr / norma).tolist()
        else:
            return []
            
except ImportError:
    print("NumPy no está instalado. Solo funcionará la versión pura.")


if __name__ == "__main__":
    valores = [10, 20, 30]
    print("Original:", valores)
    
    print("\n--- Python Puro ---")
    print("MinMax:", normalizar_pura(valores, "minmax"))
    print("Z-Score:", normalizar_pura(valores, "zscore"))
    print("Unit:", normalizar_pura(valores, "unit"))


    if numpy_activo:
        print("\n--- NumPy ---")
        print("MinMax:", normalizar_numpy(valores, "minmax"))
        print("Z-Score:", normalizar_numpy(valores, "zscore"))
        print("Unit:", normalizar_numpy(valores, "unit"))