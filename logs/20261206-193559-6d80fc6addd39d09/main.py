chuoi=list(input().split())
dem={}
for c in chuoi:
  dem.get(c,1)
  dem.append(c)
print(dem)