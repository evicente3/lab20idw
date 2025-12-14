print("--- Calculadora de Impuestos ---")

while True:
    texto = input("Ingresa sueldo mensual : ")   
    sueldo = float(texto)
    anual = sueldo * 14
    print("Ingreso Anual:", anual)
    impuesto1 = 0
    impuesto2 = 0
    impuesto3 = 0
    impuesto4 = 0
    if anual <= 20000:
        impuesto1 = 0

    elif anual <= 50000:
        sobrante = anual - 20000
        impuesto2 = sobrante * 0.10

    elif anual <= 100000:
        impuesto2 = 3000
        sobrante = anual - 50000
        impuesto3 = sobrante * 0.20

    else:
        impuesto2 = 3000
        impuesto3 = 10000
        sobrante = anual - 100000
        impuesto4 = sobrante * 0.30
    total = impuesto1 + impuesto2 + impuesto3 + impuesto4
    print("Impuesto Tramo 1 (0%):", impuesto1)
    print("Impuesto Tramo 2 (10%):", impuesto2)
    print("Impuesto Tramo 3 (20%):", impuesto3)
    print("Impuesto Tramo 4 (30%):", impuesto4)
    print("TOTAL A PAGAR:", total)
    if anual > 0:
        tasa = (total / anual) * 100
        print("Tasa Efectiva Real:", tasa, "%")
    else:
        print("Tasa Efectiva Real: 0%")