
import math

def calculator(): #обычный калькулятор с простыми действиями
    a = float(input("Введите первое число: "))
    op = input("Введите операцию (+, -, *, /, %): ")
    b = float(input("Введите второе число: "))

    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        result = a / b
    elif op == '%':
        result = a % b

    print(f"Результат: {a} {op} {b} = {result}")





class BSACalculator: #калькулятор площади поверхности тела(формула Мостеллера)
    

    def __init__(self, h: float, w: float):
        self.height = h
        self.weight = w

    def calculate(self):
        return math.sqrt((self.height * self.weight) / 3600)

    def __str__(self):
        return (f"BSA: {self.calculate():.3f} м² "
                f"(рост: {self.height} см, вес: {self.weight} кг)")


def bsa_calculator():
    height = float(input("Введите рост (см): "))
    weight = float(input("Введите вес (кг): "))

    bsa = BSACalculator(height, weight)
    print(bsa)

    


if __name__ == "__main__":
    d = int(input("Выберите вид калькулятора(1-Обычный, 2-BSA):"))
    if d==1:
        calculator()
    if d==2:
        bsa_calculator()
