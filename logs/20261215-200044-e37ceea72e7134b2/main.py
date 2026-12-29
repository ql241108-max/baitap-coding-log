so=int(input())
k=int(input())
ds=[]

while so==0:
  a=so%(10**5)
  ds.append(a)
  so=so-(so%10)
print(max(ds))