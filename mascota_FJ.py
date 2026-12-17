import random





class Mascota:

    def __init__(self, nombre):



        self.nombre = nombre

        self.energia = 50  # entero entre 0 y 100

        self.hambre = 50   # entero entre 0 y 100



    # ---------- Sonidos / acciones auxiliares ----------

    def ladrar(self):

        print(f"{self.nombre} dice: ¡Guau guau!")



    def maullar(self):

        print(f"{self.nombre} dice: ¡Miau miau!")


    def dormir(self):

        print(f"{self.nombre} se queda dormida... Zzz Zzz")



    # ---------- Métodos de acción ----------

    def comer(self):

        cantidad = random.randint(10, 25)

        self.hambre -= cantidad

        if self.hambre < 0:

            self.hambre = 0

        print(f"{self.nombre} ha comido y su hambre baja {cantidad} puntos.")

        self.ladrar()  # reacciona al comer



    def jugar(self):

        if self.energia >= 20:

            self.energia -= 20

            self.hambre += 15

            if self.hambre > 100:

                self.hambre = 100

            print(f"{self.nombre} ha jugado: pierde 20 de energía y gana 15 de hambre.")

            self.maullar()  # reacciona al jugar

        else:

            print(f"{self.nombre} está muy cansada para jugar.")

            self.dormir()
