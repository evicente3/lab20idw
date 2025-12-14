def generar_espiral():
    while True:
        try:
            n=int(input("ingrese el tamaño n de la matriz (>=3):"))
            if n>=3:
                break
            else:
                print("Error: el tamaño debe ser al menos 3.")
        except ValueError:
            print("Error: por favor ingrese un número entero válido.")
    matriz=[[0]*n for _ in range(n)]                  
    valor=1
    inicio_col=0
    fin_col=n-1
    inicio_fila=0
    fin_fila=n-1
    while valor<=n*n:
        for i in range(inicio_col, fin_col + 1):
            matriz[inicio_fila][i] = valor
            valor += 1
        inicio_fila += 1
        
        for i in range(inicio_fila, fin_fila + 1):
            matriz[i][fin_col] = valor
            valor += 1
        fin_col -= 1
        
        if inicio_fila <= fin_fila:
            for i in range(fin_col, inicio_col - 1, -1):
                matriz[fin_fila][i] = valor
                valor += 1
            fin_fila -= 1
            
        if inicio_col <= fin_col:
            for i in range(fin_fila, inicio_fila - 1, -1):
                matriz[i][inicio_col] = valor
                valor += 1
            inicio_col += 1
    print(f"\nMatriz Espiral {n}x{n}:")
    for fila in matriz:
        print("\t".join(f"{num:3d}" for num in fila))

if __name__ == "__main__":
    generar_espiral()        