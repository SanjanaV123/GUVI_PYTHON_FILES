''' def number(n):
    if n%2==0:
        return "even"
    else:
        return "odd"

print(number(7)) '''

'''def area(radius):
    pi=3.1415
    area=pi*radius*radius
    return area

print(area(5))'''

'''exp = lambda x : x**3
print(exp(5))'''


lst=[1,2,3,4,5,6,7,8,9]

even = list(filter(lambda x: x%2 ==0,lst))
print(even)

mul_by_2 = list(map(lambda even: even*2,even))
print(mul_by_2)

x=5
def hello():
    print(x)
