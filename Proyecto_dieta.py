# La documentacion de "json" se encuentra en:
# https://docs.python.org/es/3/library/json.html
import json


with open("alimentos.json", "r", encoding="utf-8") as diccionario:
    datos_comida = json.load(diccionario)
    comidas = datos_comida["comidas"]

with open("perfiles.json", "r", encoding="utf-8") as archivo:
    datos_perfiles = json.load(archivo)
    perfiles = datos_perfiles["perfiles"]


def pide_numero(mensaje):
    """pide un numero y lo vuelve a pedir si no es mayor a 0"""
    numero = 0
    while numero <= 0:
        try:
            numero = float(input(mensaje))
            if numero <= 0:
                print("el digito que ingresaste tiene que ser mayor a 0")
        except ValueError:
            print("favor de solo escribir numeros en este apartado")
            numero = 0
    return numero


def mostrar_menu():
    """muestra el menu y regresa la opcion que elige el usuario"""
    print("1,-calcular calorias comida")
    print("2,-calcular dieta semana")
    print("3,-agregar comida al diccionario")
    print("4,-salir")
    opcion = int(input("selecciona una opcion"))
    return opcion


def calculo_de_calorias(comida, gramos):
    """regresa las calorias que tiene la comida segun los gramos"""
    total = 0
    if comida in comidas:
        calorias_comida = comidas[comida]["calorias"]
        total = (calorias_comida / 100) * gramos
    else:
        print("esta comida no se encuentra en el diccionario actual, "
              "favor de buscar su informacion y agregarla")
    return total


def calculo_de_proteinas(comida, gramos):
    """regresa las proteinas que tiene la comida segun los gramos"""
    total = 0
    if comida in comidas:
        proteinas_comida = comidas[comida]["proteina"]
        total = (proteinas_comida / 100) * gramos
    else:
        print("esta comida no se encuentra en el diccionario actual, "
              "favor de buscar su informacion y agregarla")
    return total


def mantenimiento_diario_hombre(altura, peso, anios):
    """saca el tmb de un hombre con su altura, peso y edad"""
    tmb = (10 * peso) + (6.25 * altura) - (5 * anios) + 5
    return tmb


def mantenimiento_diario_mujer(altura, peso, anios):
    """saca el tmb de una mujer con su altura, peso y edad"""
    tmb = (10 * peso) + (6.25 * altura) - (5 * anios) - 161
    return tmb


def agrega_comida(nombre, calorias, proteina):
    """agrega la comida al diccionario y la guarda en el archivo"""
    if nombre in comidas:
        print("ese alimento ya esta en el diccionario")
    else:
        comidas[nombre] = {"calorias": calorias, "proteina": proteina}
        with open("alimentos.json", "w", encoding="utf-8") as diccionario:
            json.dump(datos_comida, diccionario, indent=4,
                      ensure_ascii=False)
        print(nombre, "se agrego al diccionario")


def mostrar_alimentos():
    """imprime los alimentos que hay en el diccionario"""
    print("alimentos disponibles")
    for nombre in comidas:
        print("-", nombre)


def pide_de_lista(mensaje, opciones):
    """pide una respuesta y la vuelve a pedir si no esta en la lista"""
    respuesta = mensaje
    while respuesta not in opciones:
        respuesta = input(mensaje).lower()
        if respuesta not in opciones:
            print("opcion no valida, "
                  "favor de escribir una dentro de la lista")
    return respuesta


def guarda_perfiles():
    """guarda los perfiles en el archivo"""
    with open("perfiles.json", "w", encoding="utf-8") as archivo:
        json.dump(datos_perfiles, archivo, indent=4, ensure_ascii=False)


def crea_perfil(nombre, altura, anios, genero, peso):
    """crea el perfil con esos datos y lo guarda en el archivo"""
    if nombre in perfiles:
        print("ese nombre ya existe, no se creo el perfil")
    else:
        fecha = input("cual es la fecha de hoy? (dd-mm-aaaa): ")
        perfiles[nombre] = {"altura": altura, "años": anios,
                            "genero": genero,
                            "registro": [{"fecha": fecha, "peso": peso}]}
        guarda_perfiles()
        print("perfil creado para", nombre)


def obtiene_peso(nombre):
    """regresa el ultimo peso guardado, o guarda uno nuevo si cambio"""
    registro = perfiles[nombre]["registro"]
    peso = registro[len(registro) - 1]["peso"]
    print("tu ultimo peso registrado es", peso)
    mismo_peso = pide_de_lista("sigue siendo ese? (si/no): ", ["si", "no"])
    if mismo_peso == "no":
        peso = pide_numero("cual es tu peso actual? ")
        fecha = input("cual es la fecha de hoy? (dd-mm-aaaa): ")
        registro.append({"fecha": fecha, "peso": peso})
        guarda_perfiles()
    return peso


opcion = 0
while opcion != 4:
    opcion = mostrar_menu()

    if opcion == 1:
        calorias = 0
        proteina = 0

        agregar_otra_comida = "si"

        while agregar_otra_comida == "si":
            mostrar_alimentos()
            lista_nombres = []
            for nombre in comidas:
                lista_nombres.append(nombre)
            comida = pide_de_lista("que alimento deseas calcular? ",
                                   lista_nombres)
            gramos = pide_numero("cuantos gramos consumiste? ")
            total_calorias = calculo_de_calorias(comida, gramos)
            total_proteinas = calculo_de_proteinas(comida, gramos)
            calorias += total_calorias
            proteina += total_proteinas
            agregar_otra_comida = input(
                "te gustaria agregar otro alimento? (si/no): ")

        print("tus calorias son", calorias, "y tus proteinas son", proteina)

    if opcion == 2:
        registro = pide_de_lista("ya tienes un perfil registrado? (si/no): ",
                                 ["si", "no"])
        if registro == "si":
            nombre = input("como te llamas? ").lower()
            if nombre in perfiles:
                altura = perfiles[nombre]["altura"]
                anios = perfiles[nombre]["años"]
                genero = perfiles[nombre]["genero"]
                peso = obtiene_peso(nombre)
            else:
                print("no encontre ese perfil, vamos a llenar los datos")
                registro = "no"
        if registro == "no":
            altura = pide_numero("cuantos cm mides? ")
            peso = pide_numero("cual es tu peso actual? ")
            anios = int(pide_numero("cuantos años tienes? "))
            genero = pide_de_lista("cual es tu genero? (hombre/mujer): ",
                                   ["hombre", "mujer"])

        imc = (peso * 10000) / altura ** 2
        if genero == "hombre":
            tmb = mantenimiento_diario_hombre(altura, peso, anios)
        else:
            tmb = mantenimiento_diario_mujer(altura, peso, anios)

        actividad = pide_de_lista("que tanta actividad fisica haces? "
                                  "(1, 2, 3, 4, 5): ",
                                  ["1", "2", "3", "4", "5"])
        if actividad == "1":
            factor = 1.2
        elif actividad == "2":
            factor = 1.375
        elif actividad == "3":
            factor = 1.55
        elif actividad == "4":
            factor = 1.725
        else:
            factor = 1.9
        meta_calorica = tmb * factor
        print("tus calorias de mantenimiento son", meta_calorica)

        etapa = pide_de_lista("en que etapa de tu dieta estas? "
                              "(volumen/definicion): ",
                              ["volumen", "definicion"])
        if etapa == "volumen":
            proteinas_diarias = peso * 2
            if imc < 18.5:
                calorias_totales = meta_calorica + 600
                print("debido a tu IMC haremos un aumento mayor y tus "
                      "calorias diarias seran", calorias_totales,
                      "favor de reevaluar en dos semanas")
            else:
                calorias_totales = meta_calorica + 400
                print("para continuar con un volumen productivo deberas "
                      "aumentar tu ingesta diaria a", calorias_totales,
                      "calorias diarias")
        if etapa == "definicion":
            proteinas_diarias = peso * 2.5
            if imc > 25:
                calorias_totales = meta_calorica - 600
                print("debido a tu IMC haremos una definicion un poco "
                      "mas agresiva y tus calorias diarias seran",
                      calorias_totales,
                      "favor de reevaluar en dos semanas")
            else:
                calorias_totales = meta_calorica - 300
                print("para definir tendras que bajar a", calorias_totales,
                      "calorias diarias")

        ver_proteinas = pide_de_lista("te gustaria saber cuantas proteinas "
                                      "deberias estar comiendo diariamente? "
                                      "(si/no): ", ["si", "no"])
        if ver_proteinas == "si":
            print("deberias estar comiendo", proteinas_diarias,
                  "gr de proteina diaria")
        else:
            print("gracias por utilizar la calculadora")

        if registro == "no":
            crear = pide_de_lista("quieres crear tu perfil con estos datos? "
                                  "(si/no): ", ["si", "no"])
            if crear == "si":
                nombre = input("con que nombre lo guardamos? ").lower()
                crea_perfil(nombre, altura, anios, genero, peso)

    if opcion == 3:
        nombre = input("como se llama el alimento? ").lower()
        calorias = pide_numero("cuantas calorias tiene por 100 gramos? ")
        proteina = pide_numero("cuantos gramos de proteina tiene por "
                               "100 gramos? ")
        agrega_comida(nombre, calorias, proteina)

    if opcion == 4:
        print("Muchas gracias por utilizar este programa")