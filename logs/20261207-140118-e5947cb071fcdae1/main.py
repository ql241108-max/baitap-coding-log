n=int(input())
a={}
k=int(input())
for i in range(n):
  key,val=input().split()
  if int(val)>k:
    a[key]=int(val)
print(a)
  