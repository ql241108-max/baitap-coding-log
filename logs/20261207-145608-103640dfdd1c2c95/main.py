try:
a=list(map(int,input().split()))
b=list(map(int,input().split()))
error:
  print("[]")
kq=[]
for i in a:
  for j in b:
    if i==j and i not in kq:
      kq.append(i)
print(kq)