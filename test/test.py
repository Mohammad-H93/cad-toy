from pyautocad import Autocad, APoint

acad = Autocad(create_if_not_exists=True)

p1 = APoint(0, 0)
p2 = APoint(0, 10)
P3 = APoint(5, 15)


leg = acad.model.AddLine(p1, p2)
head = acad.model.AddLine(p2, P3)

leg.offset(10)
