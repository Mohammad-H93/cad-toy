import win32com.client
import pythoncom

acad = win32com.client.Dispatch("AutoCAD.Application")
acad.Visible = True

doc = acad.ActiveDocument
ms = doc.ModelSpace

def v_double(seq):
    return win32com.client.VARIANT(
        pythoncom.VT_ARRAY | pythoncom.VT_R8,
        tuple(float(x) for x in seq)
    )

def v_obj(seq):
    return win32com.client.VARIANT(
        pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH,
        tuple(seq)
    )

pline = ms.AddPolyline(v_double([
    0, 0, 0,
    100, 0, 0,
    100, 50, 0,
    0, 50, 0,
    0, 0, 0
]))
pline.Closed = True
hatch = ms.AddHatch(0, "ANSI31", True)
hatch.AppendOuterLoop(v_obj([pline]))

hatch.Evaluate()
doc.Regen(True)