a=eval(input())
m=int(input())
kq=[]
for i in range(len(a)):
  for j in range(len(a)):
    kt=sum(a[i:j])%m
    kq.append(kt)
print(min(kq))