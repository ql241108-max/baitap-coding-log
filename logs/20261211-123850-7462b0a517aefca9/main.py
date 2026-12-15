n=int(input())
a={}
k=int(input())
for i in range(n):
  b,c=input().split()
  if int(c)>k:
    a[b]=int(c)
print(a)
  