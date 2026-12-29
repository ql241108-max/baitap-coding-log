chuoi=list(input().split())
dem={}
for c in chuoi:
  dem.get(c,1)
  dem[c]=dem
print(dem)