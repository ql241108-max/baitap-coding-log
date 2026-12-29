chuoi=list(input().split())
dem={}
for c in chuoi:
  dem[c]=dem.get(c,1)+1 
print(dem)