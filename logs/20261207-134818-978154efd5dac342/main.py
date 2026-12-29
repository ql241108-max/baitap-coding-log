name=input()
sinh_nhat=list(input().split('-'))
current_year=int(input())
kq={}
if current_year-int(sinh_nhat[2])<0:
  print(f"Calculated age is negative ({current_year-int(sinh_nhat[2])})!")
else:
  kq['name']=name
  kq['age']=current_year-int(sinh_nhat[2])
  print(kq)