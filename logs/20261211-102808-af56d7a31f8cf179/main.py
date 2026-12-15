a,b=map(int,input().split())
tong=0
nt=[]
if a>1:
  for i in range(a,b+1):
    for j in range(2,i):
      if i%j==0:
        i=0
        break
    tong+=i
print(tong)