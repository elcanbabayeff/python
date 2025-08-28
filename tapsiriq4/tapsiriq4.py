ededler=[]
cem=0
while True:
    x=float(input("Ədəd daxil edin (dayandırmaq üçün 0 yazın):"))
    if x==0:
        break
    ededler.append(x)
for i in range(len(ededler)):
    cem=cem+ededler[i-1]
print("Ədədlərin cəmi:",cem)