a=list(map(int,input()))
b=0
for i in range(len(a)-1):
  if a[i]==min(a[i:]):
    continue 
  for j in range(i,len(a)):
    if a[j]==min(a[i:]) and a[i]!=min(a[i:]):
      a[i],a[j]=a[j],a[i]
      b=1
      break 
  if b==1:
    break 
# for i in range(len(a)):
#   if a[0]==0:
#     continue
#   else:
    print(a[i],end="")
