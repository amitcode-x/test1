'''
def f(n):
    if n <= 0:
        return 0
    elif n==1:
        return 1
    else:
        return f(n-1)+ f(n-2)
n = int(input())
for i in range(n):
    print(f(i), end = ' ')
    
'''


n = int()
a = 0
b =1
for i in range(n):
    print(a, end=' ')
    c = a+b
    a=b
    b = c
