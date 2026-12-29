chuoi=list(input())
chu=list(input())
dem=0
for i in range(0,len(chuoi)-len(chu)+1):
  if chu==chuoi[i:i+len(chu)]:
    dem+=1
print(dem)
print(chuoi)
    
    

      