a=float(input("a="))
b=float(input("b="))
x=input("Əməliyyat növü daxil edin(+,-,*,/):")
if x=="+":
    print("Cavab:",a+b)
elif x=="-":
    print("Cavab:",a-b)
elif x=="*":
    print("Cavab:",a*b)
elif x=="/":
    if b!=0:
        print("Cavab:",a/b)
    else:
        print("Sıfıra bölmək olmaz")
else:
    print("Düzgün əməliyyat növü daxil edin")