n=int(input())
a={}
k=int(input())
for i in range(n):
  b,c=input().split()
  if int(c)>k:
    print(b,c)
  