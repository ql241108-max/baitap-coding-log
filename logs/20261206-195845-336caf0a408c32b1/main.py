so=list(map(int,input().split()))
new=[]
for i in range(1,len(so)):
  tong=0
  for c in range(i):
    tong+=so[c]
    new.append(tong)
print(new)