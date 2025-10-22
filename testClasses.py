
class MyClass:
    def __init__(self):
        self._value = 10

    @property
    def value(self):
        return self._value


obj = MyClass()

print(obj.value)  
