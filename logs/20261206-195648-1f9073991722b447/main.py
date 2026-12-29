so=list(map(int,input().split()))
new=[]
for i in range(1,len(so)):
  for c in range(i):
    new[i-1]+=so[c]
print(new)