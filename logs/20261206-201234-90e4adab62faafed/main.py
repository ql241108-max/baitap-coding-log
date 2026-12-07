so=list(map(int,input().split()))
kq=[]
for i in so:
  if i not in kq:
    kq.append(i) 
print(kq)