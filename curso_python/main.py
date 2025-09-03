"""

from curso_python.figuras.cuadrado import area_cuadrado, perimetro_cuadrado

lado = 5

cuadrado = {
    "lado": lado,
    "area": area_cuadrado(lado),
    "perimetro": perimetro_cuadrado(lado)
}

print(cuadrado)


"""

from figuras.circulo import area_circulo, perimetro_circulo
from figuras.cuadrado import area_cuadrado, perimetro_cuadrado

lado =10
cuadrado={
    "lado": lado,
    "area": area_cuadrado(lado),
    "perimetro": perimetro_cuadrado(lado)
}

radio = 7
circulo ={
    "radio": radio,
    "area": area_circulo(radio),
    "perimetro": perimetro_circulo(radio)
}

print(cuadrado)
print(circulo)