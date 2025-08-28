def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        x=1
        for i in range(n,0,-1):
            x=x*i
        return x
n=int(input("Ədəd daxil edin:"))
print(factorial(n))