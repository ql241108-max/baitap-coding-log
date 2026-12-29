so=list(map(int,input().split()))
k=int(input())
for i in range(k):
  so.append(so[0])
  so.remove(so[0])
print(tuple(so))