so=list(map(int,input().split()))
for i in range(1,len(so)):
  for c in range(i):
    so[i]+=so[c]
print(so)