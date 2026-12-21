a=int(input())
a1=1
a2=1
vt=3
if a==0:
  print("Nhap so nguyen duong")
else:
  while a2<a:
    t=a1+a2
    a1=a2
    a2=t
    vt+=1
  print(a2,vt)