so=list(map(int,input().split()))
new=[]
for i in range(1,len(so)):
  tong=0
  for c in range(i+1):
    tong+=so[c]
    new.append(tong)
print(new)