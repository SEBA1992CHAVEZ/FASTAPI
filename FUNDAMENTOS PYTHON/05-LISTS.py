
list_numbers = [1, 2, 3, 4, 5] # comienza desde la posicion 0
list_letters = ["a", "b", "c", "d", "e"]
list_mixed = [1, "a", 2, "b", 3, "c"]

shopping_cart = ["apple", "banana", "orange"]

#metodos

#append
print(list_numbers)

list_numbers.append(100)

print(list_numbers)

#remove

print(list_numbers.remove(4))
print(list_numbers.remove(100))
print(list_numbers)

list_numbers.count(2) #cuenta cuantas veces aparece el numero 2 en la lista
print(list_numbers.count(2))

list_numbers.index(3) #devuelve la posicion del numero 3 en la lista
print(list_numbers.index(3))

list_numbers.sort() #ordena la lista de menor a mayor
print(list_numbers)

list_numbers.reverse() #invierte la lista
print(list_numbers) 