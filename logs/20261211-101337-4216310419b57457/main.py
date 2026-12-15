a,b=map(int,input().split())
tong=0
nt=[]
if a>1:
  for i in range(a,b+1):
    for j in range(2,i):
      if i%j==0:
        break
      else:
        nt.append(i)
print(sum(nt))