class Date:
    def __init__(self, day, month, year):
      #your code here
      self.day,self.month,self.year=day,month,year
    def is_valid(self):
      #your code here
      
    def next_day(self):
      #your code here

# Nhap du lieu
s = input().strip()
d, m, y = map(int, s.split("/"))
date1 = Date(d, m, y)
if not date1.is_valid():
    print("INVALID")
else:
    date1.next_day()
    print(f"{date1.day:02d}/{date1.month:02d}/{date1.year}")
