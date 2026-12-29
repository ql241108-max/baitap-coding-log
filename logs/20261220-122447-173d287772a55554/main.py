a=list(input())
dem={}
for i in a:
  if i not in dem:
    dem[i]=1
  else:
    dem[i]+=1
# if dem["{"]!=dem["}"] or dem["["]!=dem["]"] or dem["("]!=dem[")"] or dem["<"]!=dem[">"]:
  for i,j in dem.items():
    print(i,end="")
  # print("NO")

  