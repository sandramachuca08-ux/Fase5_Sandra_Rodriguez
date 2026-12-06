
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Estudiante: Sandra Margarita Rodriguez Machuca
# Problema 2: Promociones en productos de un restaurante

CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 15000
DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


def mostrar_informe(productos):
    print("\n==============================================")
    print("       INFORME DE PROMOCIONES")
    print("==============================================")
    print("{:<22} {:>12} {:>14}".format(
        "PRODUCTO", "PRECIO BASE", "PRECIO FINAL"
    ))
    print("----------------------------------------------")

    for producto in productos:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        print("{:<22} ${:>11,.0f} ${:>13,.0f}".format(
            nombre, precio_base, precio_final
        ))

    print("==============================================")


productos = [
    ["Limonada", "Bebidas", 18000],
    ["Jugo natural", "Bebidas", 12000],
    ["Cafe especial", "Bebidas", 20000],
    ["Hamburguesa", "Comidas", 25000],
    ["Ensalada", "Comidas", 16000],
    ["Postre de chocolate", "Postres", 17000]
]


def main():
    print("SISTEMA DE PROMOCIONES DEL RESTAURANTE")
    print("Categoria objetivo:", CATEGORIA_OBJETIVO)
    print("Umbral de precio: $", UMBRAL_PRECIO)
    print("Descuento aplicado: 15 %")

    mostrar_informe(productos)


if __name__ == "__main__":
    main()
