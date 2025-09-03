"""

languages="python","c","c++"
print(languages)

languages1={'nombre': "python","creador": "Alex"}
print(languages1)

print(languages1["creador"])
languages1["anio_lanzamiento"]=1999

print(languages1)

print(languages1.items())



print(languages1.values())

set = {1,2,3,4}

print(set)

set.add(6.7)

print(set)

set.discard(1)

print(set)

"""
"""nombre = "Alex"
edad = 45
longitud_nombre=len(nombre)

print(longitud_nombre)

if edad >= 20 and edad <= 29:
    print(nombre,"está joven")
elif edad >=30 and edad <=39:
    print(nombre,"está adulto")
else:
    print(nombre,"está viejo")
    
    

for caracter in nombre:
    print(caracter)
 
 
for i in range(len(nombre)):
    print("Índice",i,":",nombre[i])
    

"""
"""
languages=["python","java","goland"]

for i in languages:
    if i == "java":
        continue
    print(i)

"""
"""
for element in range(1,5):
    print(element)
    
"""
"""
#while

i = 1 
while i <= 5:
    print(i)
    i += 1
    if i == 3:
        break

"""

#iterar lista

"""
languages=["python","java","goland"]

for elemento in languages:
    print(elemento)
    
for index in range(len(languages)):
    print(languages[index])
   
"""

"""
languages=["python","java","goland"]

i=0

while i < len(languages):
    print(languages[i])
    i += 1
    

"""

"""
languages={
    "nombre":"Python",
    "creador":"a"
}

for llave in languages:
    print("llave:",llave)
    print("valor:",languages[llave])
    
for elemento in languages.keys():
    print(elemento)

for elemento in languages.values():
    print(elemento)
        
for elemento in languages.items():
    print(elemento)
    
"""

    
frutas = ["manzana", "naranja", "piña"]

"""
for fruta in frutas:
    x = 0
    for letra in fruta:
        x += 1
    print("fruta: ", fruta)
    print("tiene: ", x, " letras")
"""
"""
for fruta in frutas:
    x=0
    print(fruta)
    for letra in fruta:
        x+=1
        print(x)
    
""" 
"""    
for fruta in frutas:
    x = 0
    for letra in fruta:
        x += 1
print("fruta: ", fruta)
print("tiene: ", x, " letras")

"""

"""
for fruta in frutas:
    x = 0
for letra in fruta:
    x += 1
print("fruta: ", fruta)
print("tiene: ", x, " letras")

"""

"""
for fruta in frutas:
    x = 0
for letra in fruta:
    x += 1
    print("fruta: ", fruta)
    print("tiene: ", x, " letras")
    
"""

"""
a=10
b=2
c=3

if a > b:
    if b > c:
        print (b)
elif b > c:
    print(c)
if c > b:
    print(a)
else:
    print(a,b,c)
    
    
"""
"""

def funcion():
    print("hola mundo")
    
funcion()

import datetime as dt

hora_actual=dt.datetime.now()

print(hora_actual)

"""
