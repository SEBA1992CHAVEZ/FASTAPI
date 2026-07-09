

#and

age = 25 
license = True

if age >= 18 and license:
    print("You are eligible to drive.")
else:
    print("You are not eligible to drive.")


#OR 

is_student = True
memership = False

if is_student or memership:
    print("Obtienes precio especial.")
else:
    print ("No obtienes precio especial.")


#NOT

is_admind = True 

if not is_admind:
    print("Acceso denegado.")
else :
    print("Bienvenido al sistema.")


#Short circuiting

name = "seba"

print(name and name.upper()) #True