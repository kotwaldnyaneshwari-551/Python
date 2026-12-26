#why comma in front of args in multithread
A = 11
B = "11"
C = (11)
D = [11]
E = (11,)

print(type(A)) #int
print(type(B)) #string
print(type(C)) #int not a tuple it is int
print(type(D)) #list
print(type(E)) #tuple