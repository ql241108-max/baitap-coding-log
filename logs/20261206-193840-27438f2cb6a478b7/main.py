chuoi=list(input().split())
dem={}
for c in chuoi:
  dem.get(c,1)+1
  dem[c]=1
print(dem)