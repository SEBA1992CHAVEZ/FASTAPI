
#DICCIONARIOS, NOMBRE QUE SE LE APLICA EN PYTHON A LOS OBJETOS JSON, 
# SON PARECIDOS A LOS OBJETOS JSON, PERO NO SON LO MISMO, YA QUE LOS DICCIONARIOS SON MUTABLES Y LOS OBJETOS JSON NO LO SON.

user={
    "name":"Seba",
    "age":25,
    "license":True,
}

print(user)

user["name"] = "Sebastian" #esto no se puede hacer en un objeto JSON, pero si en un diccionario
user["age"] = 26 #esto no se puede hacer en un objeto JSON, pero si en un diccionario

print(user)

user["Direccion"] = "Calle falsa 123" #esto no se puede hacer en un objeto JSON, pero si en un diccionario
print(user)

#values, items, keys
print(user.values()) #devuelve los valores del diccionario
print(user.items()) #devuelve los pares clave-valor del diccionario
print(user.keys()) #devuelve las claves del diccionario