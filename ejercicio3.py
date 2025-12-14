def calcular_salario_3():
    print("--- Calculadora de Salario Bruto, Descuentos y Neto ---")
    salario_base = float(input("Ingrese Salario Base: "))
    horas_extras = float(input("Ingrese Horas Extras: "))
    pago_hora_extra = float(input("Ingrese Pago por Hora Extra: "))
    bono = float(input("Ingrese Bono: "))

    afp_porcentaje = float(input("Ingrese AFP (%): ")) 
    salud_porcentaje = float(input("Ingrese Salud (%): ")) 

    ingresos_adicionales = (horas_extras * pago_hora_extra) + bono
    salario_bruto = salario_base + ingresos_adicionales
    descuento_afp = salario_base * (afp_porcentaje / 100)
    descuento_salud = salario_base * (salud_porcentaje / 100)
    descuentos_totales = descuento_afp + descuento_salud
    salario_neto = salario_bruto - descuentos_totales
    
    print("\n--- Resultados del Salario ---")
    print(f"Salario Bruto (sin descuentos): {salario_bruto:.2f}")
    print(f"Descuentos Totales Aplicados:   -{descuentos_totales:.2f}")
    print(f"SALARIO NETO A RECIBIR:         {salario_neto:.2f}")
calcular_salario_3()