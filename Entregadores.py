import time
import random
class Entregadores:
    def __init__(self, data, atv=True, next=None, prev=None):
        self.data = data
        self.atv = atv
        self.next = next
        self.prev = prev

class Lista_circular:
    def __init__(self):
        self.head = None
        self.tail = None

    def mostrar_lista(self):
        if self.head is None:
            print('Lista VAZIA!')
            return

        atual = self.head

        while True:
            if atual.atv is True:
                print(f"{atual.data} (Disponível)")
            else:
                print(f"{atual.data} (Entregando))")
            atual = atual.next

            if atual == self.head:
                break

    def inserir_inicio(self, data):
        novo = Entregadores(data)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
            novo.next = novo
            novo.prev = novo
        else:
            novo.next = self.head
            novo.prev = self.tail
            self.head.prev = novo
            self.head = novo
            self.tail.next = novo

    def remover_inicio(self):
        if self.head is None:
            return
    
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = self.tail
            self.tail.next = self.head

    def inserir_fim(self, data):
        novo = Entregadores(data)
        if self.tail is None: 
            self.head = novo
            self.tail = novo
            novo.next = novo
            novo.prev = novo
        else:
            novo.prev = self.tail
            novo.next = self.head
            self.tail.next = novo
            self.tail = novo
            self.head.prev = novo

    def remover_fim(self):
        if self.tail is None:
            return

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            penultimo = self.tail.prev
            penultimo.next = self.head
            self.head.prev = penultimo
            self.tail = penultimo

    def inatividade(self):
        if self.head is None:
            return
        atual = self.head
        while True:
            if atual.atv == True:
                atual.atv = False
                return
            atual = atual.next
            if atual == self.head:
                return
            
    def atividade(self):
        if self.head is None:
            return
        atual = self.head
        while True:
            if atual.atv == False:
                atual.atv = True
                return
            atual = atual.next
            if atual == self.head:
                return


#ent = Lista_circular()
#
#for i in range(3):
#    ent.inserir_fim(f"Entregador {i}")
#while True:
#    ent.mostrar_lista()
#    if ent.tail.atv is True:
#        time.sleep(1.5)
#        ent.inatividade()
#    else:
#        time.sleep(1.5)
#        ent.atividade()
