import os
os.system("cls")

IVA = 0.19
PRESUPUESTO_MAXIMO = 50000000
PRESUPUESTO_AJUSTADO = PRESUPUESTO_MAXIMO * 1.1

try:
    print("Bienvenido a presupuestosrapidos.com confia mi pana que no vamos a vender tus datos guiño guiño\n")
    
    #datos usuarios
    nombre = input("Ingrese nombre del proyecto:\n")
    metros = float(input("Ingrese cantidad de metros a trabajar:\n"))
    while metros <= 0:
        metros = float(input("El valor ingresado debe ser mayor a 0.\nIngrese cantidad de metros:\n"))
    costo_metros = float(input("Ingrese costo metros cuadrados:"))
    while costo_metros <= 0:
        costo_metros = float(input("El costo no puede ser menor o igual a 0.\nIngrese costo metros cuadrados:"))
    trabajadores = int(input("Ingrese cantidad de trabajadores:\n"))
    while trabajadores <= 0:
        trabajadores = int(input("La cantidad de trabajadores no puede ser menor o igual a 0.\nIngrese cantidad de trabajadores:\n"))
    sueldo = float(input("Ingrese sueldo de sus trabajadores:\n"))
    while sueldo <= 0:
        sueldo = float(input("El sueldo no puede ser menor o igual a 0.\nIngrese sueldo de los trabajadores:\n"))
    
    
    #sub procesos
    costo_materiales = metros * costo_metros
    costo_mano_obra = trabajadores * sueldo
    costo_neto = costo_mano_obra + costo_materiales
    calculo_iva = costo_neto * IVA
    total = costo_neto + calculo_iva
    total_redondeado = round(total,2)
    
    #print
    print("\n----RESUMEN----")
    print(f"Nombre proyecto:{nombre}")
    print(f"Costo proyecto:{total_redondeado}")
    if total <= PRESUPUESTO_MAXIMO:
        print("Estado proyecto: Dentro del presupuesto.")
    elif total <= PRESUPUESTO_AJUSTADO:
        print("Estado proyecto: Presupuesto ajustado.")
    else:
        print("Estado proyecto: Fuera de presupuesto.")

except:
    print("Los datos ingresados no son validos.")






