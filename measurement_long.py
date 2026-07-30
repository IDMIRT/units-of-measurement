from functools import total_ordering

@total_ordering
class Millimeter:
    label = 'миллиметр'
    ratio = 1    

    def __init__(self, value):
        
        if isinstance (value,float): 
            self._value = value
        elif isinstance(value, int):
            self._value = float(value)       
        
        elif isinstance(value, (Centimeter,Meter,Inche)): 
            self._value= value.as_millimeters()/self.ratio
            if isinstance(self._value,int):            
                self._value = round(float(self._value),2)
        else:
            raise ValueError(f"Ошибочное значение {value}")

        

    def as_millimeters(self):
        return float(self._value*self.ratio)

    
    def __add__(self,other):

        value_mm = self.as_millimeters() + other.as_millimeters()
        current_value = round(value_mm/self.ratio,2)

        return type(self)(current_value)


    def __sub__(self,other):

        value_mm = self.as_millimeters() - other.as_millimeters()
        current_value = round(value_mm/self.ratio,2)

        return type(self)(current_value)


    def __mul__(self,factor):

        value_mm = self.as_millimeters() * factor
        current_value = round(value_mm/self.ratio,2)

        return type(self)(current_value)


    def __truediv__(self, factor):

        value_mm = self.as_millimeters() / factor
        current_value = round(value_mm/self.ratio,2)
        
        return type(self)(current_value)
    

    def __repr__(self): 
        return f"{type(self).__name__}({self._value})"


    def __hash__(self):
        return hash(self.as_millimeters())


    def __eq__(self, other):

        if hash(other) == hash(self):
            return True
        else:
            return False

    def __le__(self, other):

        if self.as_millimeters()  < other.as_millimeters(): 
            return True
        elif self.as_millimeters() == other.as_millimeters():
            return False
        else:
            return False

    def __int__(self):

       return int(self.as_millimeters())


    def __float__(self):

        return float(self.as_millimeters())
        
    


class Centimeter(Millimeter):
    label ='Сантиметр'
    ratio = 10

    def __init__ (self,value):
        super().__init__(value)
        
class Meter(Millimeter):
    label ='Метр'
    ratio = 1000        

    def __init__(self,value):
        super().__init__(value)
    

class Inche(Millimeter):
    label ='Дюйм'
    ratio = 25.4
         
    def __init__(self,value):
        super().__init__(value)
           

# a = Millimeter(20)
# print(a)
# print(a.as_millimeters())
# b = Centimeter(10)
# print(b)
# print(b.as_millimeters())
c = Inche(1)
print(c)
print(c.as_millimeters())
# d = Inche(5)
# print(d)
# print(d.as_millimeters())

d1 = Centimeter(c)
print(d1)
# tt = (d1==c)
# print(tt)
# print(d1)
# print(d1._value)
# d = d1+c
# print(d)
# e = d1-c
# print(e)
# f = d1/2
# print(f)
print(int(d1))