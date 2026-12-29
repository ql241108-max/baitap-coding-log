a=list(input())
dem={"{":0,"}":0,"[":0,"]":0,"(":0,")":0}
for i in a:
  dem[i]+=1 
if dem["{"]!=dem["}"] or dem["["]!=dem["]"] or dem["("]!=dem[")"]:
  print("NO")
else:
  