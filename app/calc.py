# Aquí están las funciones matemáticas: sumar, restar, dividir, multiplicar, raíz cuadrada, logaritmo, etc.
import app
import math


class InvalidPermissions(Exception):
    pass


class Calculator:
    def add(self, x, y):
        self.check_types(x, y)
        return x + y

    def substract(self, x, y):
        self.check_types(x, y)
        return x - y

    def multiply(self, x, y, user=None):
        if not app.util.validate_permissions(f"{x} * {y}", user):
            raise InvalidPermissions('User has no permissions')

        self.check_types(x, y)
        return x * y

    def divide(self, x, y):
        self.check_types(x, y)
        if y == 0:
            raise TypeError("Division por cero no es posible")

        return x / y

    def power(self, x, y):
        self.check_types(x, y)
        return x ** y
    def sqrt(self, x):
        self.check_one_type(x)
        if x < 0:
            raise TypeError("Raiz cuaadrada de numeros negaticos no es posible")
        return math.sqrt(x)

    def log10(self, x):
        self.check_one_type(x)
        if x <= 0:
            raise TypeError("Log10 solo es definido para numeros positivos ymayores a 0")
        return math.log10(x)

    def check_types(self, x, y):
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise TypeError("Parameters must be numbers")
    
    # 
    def check_one_type(self, x):
        if not isinstance(x, (int, float)):
            raise TypeError("Parameter must be a number")

    #implemento metodo estatico para tambien saber como probar este tipo de metodos.
    @staticmethod
    def is_number(value):
        return isinstance(value, (int, float))


if __name__ == "__main__":  # pragma: no cover
    calc = Calculator()
    result = calc.add(2, 2)
    print(result)
