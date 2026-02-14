import macht 
class Triangulo:
    #ATRIBUTOS 
    def __init__(self):
        self.__Lado1 = 0
        self.__Lado2 = 0
        self.__Lado3 = 0
    
    #GET
    def get_Lado1 (self):
        return self.__Lado1 

    def get_Lado2(self):
        return self.__Lado2

    def get_Lado3 (self):
        return self.__Lado3
    
    #SET
    def set.__Lado1 (self, Lado1):
        self.__Lado1 = Lado1 

    def set.__Lado2 (self. Lado2):
        self.__Lado2 = Lado2

    def set.__Lado3 (self, Lado3):
        self.__Lado3 = Lado3

    #ACCIONES
    def esTriangulo (self):
        return self.__Lado1 + self.__Lado2 > self.__Lado3 
        and self.__Lado1 + self.__Lado3 > self.__Lado2
        and self.__Lado2 + self.__Lado3 > self.__Lado1 

    def tipoTriangulo (self):
        if self.__Lado1 == self.__Lado2 and self.__Lado3:
            return "Equilatero"
        
        elif self.__Lado1 != self.__Lado2 and self.__Lado2 != self.__Lado3 and self.__Lado1 != self.__Lado3
        return "Escaleno"

        else:
            return "Isoceles"

    def area (self):
        sp = (self.__Lado1 + self.__Lado2 + self.__Lado3) / 2
        a = macht.sqrt (sp * (sp - self.__Lado1) * (sp - self.__Lado2) * (slf.__Lado3)) 
        return a 

    def perimetro ( self):
        return sel.__Lado1 + self.__Lado2 + self.__Lado3 

