
# x =3
# n = int(input("Enter the value of n: "))
# r = 1
# for i in range(n):
#     result *= x
# print(r)


def p(x, n):
    if n == 0:
        return 1
    else:
        return x * p(x, n - 1)
x = 3
n = int(input("enter the value of n: "))
print(p(x, n))




def p(x, n):
    if n == 0:
        return 1
    elif n % 2 == 0:
        hf = p(x, n // 2)
        return hf * hf
    else:
        return x * p(x, n - 1)
x = 3
n = int(input("enter the value of n: "))
print(p(x, n))





