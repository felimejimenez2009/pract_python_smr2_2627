import random
2

3

4
class Mascota:
5
    def __init__(self, nombre):
6


        self.nombre = nombre
7
        self.energia = 50  # entero entre 0 y 100
8
        self.hambre = 50   # entero entre 0 y 100
9

10
    # ---------- Sonidos / acciones auxiliares ----------
11
    def ladrar(self):
12
        print(f"{self.nombre} dice: ¡Guau guau!")
13

14
    def maullar(self):
15
        print(f"{self.nombre} dice: ¡Miau miau!")
16

17
    def dormir(self):
18
        print(f"{self.nombre} se queda dormida... Zzz Zzz")
19

20
    # ---------- Métodos de acción ----------
21
    def comer(self):
22
        cantidad = random.randint(10, 25)
23
        self.hambre -= cantidad
24
        if self.hambre < 0:
25
            self.hambre = 0
26
        print(f"{self.nombre} ha comido y su hambre baja {cantidad} puntos.")
27
        self.ladrar()  # reacciona al comer
28

29
    def jugar(self):
30
        if self.energia >= 20:
31
            self.energia -= 20
32
            self.hambre += 15
33
            if self.hambre > 100:
34
                self.hambre = 100
35
            print(f"{self.nombre} ha jugado: pierde 20 de energía y gana 15 de hambre.")
36
            self.maullar()  # reacciona al jugar
37
        else:
38
            print(f"{self.nombre} está muy cansada para jugar.")
39
            self.dormir()
