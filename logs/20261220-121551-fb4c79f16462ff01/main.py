a=list(input())
dem={"{":0,"}":0,"[":0,"]":0,"(":0,")":0}
for i in a:
  dem[i]+=1 
print(dem["{"])