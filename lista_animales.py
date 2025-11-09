follow = True
animal=[]
print("bienvenido a tu lista de animales")
while follow:
    print("\n1. crea un nuevo animal      2. listar todos los animales\n3. borra un animal por posicion      4. borra un animal por su nombre\n5. borra todos losa animales      6.listar un animal por posicion")
    choice = int(input("que opcion deseas realizar?\n"))
    
    if choice == 1:
        while follow:
            animal_input = input("ingrese el nombre del animal(escriba N para salir): ")
            if animal_input.lower() == "n":
                break
            animal.append(animal_input)
            new_animal =input("deseas agregar otro animal? S/N: ")
            if new_animal.lower() != "s":
                break
            
    elif choice == 2:
        
        print(f"sus animales son{animal}") 
        
    elif choice ==3:
        print(f"su lista actual es: {animal}")
        delete_animal=int(input("cual es la posicion del animal qeu desea borrar?:  "))
        animal.pop(delete_animal - 1)
        print(f"\nAnimal eliminado. ahora sus animales son{animal}\n")    
    elif choice == 4:
        print(f"tus animales son:{animal}")
        while follow:
            delete_animal_by_name=input("\nque animal deseas eliminar?: ")     
            
            try:
                animal.remove(delete_animal_by_name)
                print(f"\nel Animal {delete_animal_by_name} eliminado. La lista ahora es: {animal}\n")
                break
            except ValueError:
                print(f"\nError: El animal '{delete_animal_by_name}' no está en la lista.\n") 
    elif choice == 5:
        animal.clear()
        print(f"todos sus animales han sido borrados.\n tu lista es:\n {animal} ")
    elif choice == 6:
        while follow:
            list_animal = int(input("ingrese la posicion del animal que desea ver: "))
            try:
                show_animal = animal[list_animal - 1]
                print(f"el animal en la posicion {list_animal} es {show_animal}")
                break
            except IndexError:
                print(f"ERROR: la posicion {list_animal} no existe en tu lista")
            
