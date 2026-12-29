name=input()
sinh_nhat=input().split(-)
current_year=int(input())
kq={}
if current_year-sinh_nhat[2]<0:
  print(f"Calculated age is negative({current_year-sinh_nhat[2]})")