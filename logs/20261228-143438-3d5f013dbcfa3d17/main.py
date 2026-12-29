class Cylinder:
    def __init__(self, radius, height):
      #your code here
      self.radius,self.height=radius,height
    def surface_area(self):
      #your code here
      n=3.14
      return (2*(n*self.radius**2)+(self.height*(2*n*self.radius)))
    def volume(self):
      #your code here
      n=3.14
      return (self.height*(n*self.radius**2))
# Input Data
r, h = map(float, input().split())
# Tao doi tuong hinh tru (Cylinder) ten la cylinder - Phan biet ten bien va ten cua lop
cylinder = Cylinder(r, h)

# Bat ket qua vao 2 bien bang cach goi toi phuong thuc tinh toan cua cylinder
area = cylinder.surface_area()
vol = cylinder.volume()

# In ket qua voi 2 chu so phan thap phan
print(f"{area:.2f} {vol:.2f}")
