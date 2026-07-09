

my_list = [1,2,3,4,]

addition = 0

for number in my_list: 
    print(number)
    addition += number

print(addition)


# index es la posición del elemento y number es el valor del elemento. 
    #La función enumerate() devuelve un objeto enumerado que contiene pares de índice y valor para cada elemento en la lista. 
    # list(range(100)) genera una lista de números del 0 al 99, y enumerate() nos permite iterar sobre esa lista mientras obtenemos tanto el índice como el valor de cada elemento.
for index, number in enumerate(list(range(100))): 
    print(f"Index: {index}, Number: {number*2}")


