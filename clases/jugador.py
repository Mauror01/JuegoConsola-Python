import random


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.salud = 100
        self.nivel = 1
        self.experiencia = 0

    def atacar(self):
        return random.randint(10, 20) * self.nivel

    def recibr_dano(self, dano):
        self.salud -= dano
        if self.salud <= 0:
            print(f"{self.nombre} ha sido derrotado.")
        else:
            print(f"{self.nombre} tiene {self.salud} puntos de salud.")

    def ganar_experiencia(self, experiencia):
        self.experiencia += experiencia
        print(f"{self.nombre} ha ganado {experiencia} puntos de experiencia.")
        if self.experiencia >= 100:
            self.experiencia += 1
            self.nivel = 0
            print(f"{self.nombre} ha subido de nivel. Ahora es nivel {self.nivel}")
