n=int(input())
a={}
kq={}
for i in range(n):
  b,c=input().split()
  a[b]=int(c)
k=int(input())
for key,so in a.items():
  if so > k:
    kq[key]=so   
if kq=={}:
  print("EMPTY")
else:
  for key,so in kq.items():
    ss=sorted(key)
  for i in ss:
    print(i,kq[i])
    
  
  