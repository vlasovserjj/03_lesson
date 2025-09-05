class Adress:
    def __init__(self, index, sity, street, home, flat):
        self.index = index
        self.sity = sity
        self.street = street
        self.home = home
        self.flat = flat

    def __str__(self):
        return f"{self.index}, {self.sity}, {self.street}, {self.home}, - {self.flat}"