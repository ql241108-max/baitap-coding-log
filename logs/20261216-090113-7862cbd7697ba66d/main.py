a=int(input())
ds=[]
for i in range(a):
  b=input()
  ds.append(b)
for t in range(a):
  if ds[t]=="Nemo" and t!=a-1:
    print(f"{ds[t-1]} and {ds[t+1]}")
  elif ds[t]=="Nemo" and t==a-1:
    print(f"{ds[t-1]} and {ds[0]}")
