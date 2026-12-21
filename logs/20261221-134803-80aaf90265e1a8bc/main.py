a=float(input())
b=float(input())
if a==0 and b!=0:
  print("Vo nghiem")
elif a==0 and b==0:
  print("Vo so nghiem")
else:
  print(f"{-b/a:.2f}")