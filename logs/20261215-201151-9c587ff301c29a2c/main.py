so=input()
k=int(input())
kt=[]
for i in range(len(so)-k):
  a=int(so[i:i+k])
  kt.append(a)
print(max(kt))