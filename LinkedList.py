from MyLinkedList import MyLinkedList

lista = MyLinkedList()
lista.insert_at_beginning(10)
lista.insert_at_end(20)
lista.insert_at_end(30)
print(lista)

print("Eliminar primero:", lista.delete_from_beginning())
print("Lista ahora:", lista)
print("¿Está el 20 en la lista?", lista.find(20))
print("Tamaño:", len(lista))

