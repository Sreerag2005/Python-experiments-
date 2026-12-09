import graphics.rectangle
import graphics.circle
import graphics.Dgraphics.cuboid
import graphics.Dgraphics.sphere
print("Rectangle")
l=int(input("enter the length:"))
b=int(input("enter the breadth:"))
print("area:",graphics.rectangle.area(l,b))
print("perimeter:",graphics.rectangle.perimeter(l,b))

print("cuboid")
lc=int(input("enter the length cube:"))
bc=int(input("enter the breadth cube:"))
hc=int(input("enter the height cube:"))
print("area:",graphics.Dgraphics.cuboid.area(lc,bc,hc))
print("perimeter:",graphics.Dgraphics.cuboid.perimeter(lc,bc,hc))


print("circle")
r=int(input("enter the radius:"))
print("area:",graphics.circle.area(r))
print("perimeter:",graphics.circle.perimeter(r))

print("sphere")
r1=int(input("enter the radius:"))
print("area:",graphics.Dgraphics.sphere.area(r1))
print("perimeter:",graphics.Dgraphics.sphere.perimeter(r1))


