a=list(input())
j=0
so=[]
for i in range(j,len(a)):
  if ord(a[i])>57 or ord(a[i])<48:
    continue 
  for j in range(i,len(a)):
    if ord(a[j])>57 or ord(a[j])<48:
      so.append(mapint(a[i:j]))
      break 
tong=sum(so)
print(tong,tong/len(so)) 
    
    