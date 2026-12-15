n=int(input())
a={}
for i in range(n):
  b,c=input().split()
  a[b]=int(c)
k=int(input())
for key,so in a.items():
  if so>k:
    print(key,so)
  