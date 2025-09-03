
"""
    pass

pedro = Persona()
print(type(pedro))

paco = Persona()
print(type(paco))

print(pedro == paco)  # False

"""

class Persona:
    
    atributo=123
    
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        
    def cumplir_anios(self):
        self.edad += 1
        print(f"Feliz cumpleaños #{self.edad},{self.nombre}")

paco = Persona(nombre="Paco", edad=25)

paco.cumplir_anios()

class Empleado(Persona):
    def trabajar(self, horas_trabajadas):
        self.horas_trabajadas = horas_trabajadas
        print(f"{self.nombre} ha trabajado {self.horas_trabajadas} horas.")

juan = Empleado(nombre="Juan", edad=30)

juan.trabajar(horas_trabajadas=8)
juan.cumplir_anios()