

counter = 1

while counter <= 10:
    print(f"Number: {counter}")
    counter += 1
else :
    print("Terminado el ciclo while")


    response =''
    while response != 'exit':
        response = input("Type 'exit' to exit the loop: ")
        print(f"You typed: {response}")
    else:
        print("Exited the loop")
        