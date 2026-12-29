a=list(input())
k=int(input())
bd=0
for i in range(k):
  for j in range(bd,len(a)-k+1+i):
    if a[j]==max(a[bd:len(a)-k+1+i]):
      print(a[j],end="")
      bd=j+1
      break
    