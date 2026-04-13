import win32com.client
import pythoncom


class CadAdapter:
    def __init__(self):
        self.application = win32com.client.Dispatch("AutoCAD.Application")
        self.application.Visible = True
        self.document = self.application.ActiveDocument
        self.model_space = self.document.ModelSpace

    def ensure_layer_exists(self, layer_name):
        for layer in self.document.Layers:
            if layer.Name == layer_name:
                return
        self.document.Layers.Add(layer_name)

    def clear_layer(self, layer_name):
        for cad_object in list(self.model_space):
            try:
                if cad_object.Layer == layer_name:
                    cad_object.Delete()
            except:
                pass

    def convert_points(self, points):
        flat_coordinates = []
        for point in points:
            flat_coordinates.extend([point[0], point[1], 0.0])

        return win32com.client.VARIANT(
            pythoncom.VT_ARRAY | pythoncom.VT_R8,
            tuple(flat_coordinates),
        )

    def convert_point(self, point):
        return win32com.client.VARIANT(
            pythoncom.VT_ARRAY | pythoncom.VT_R8,
            (point[0], point[1], 0.0),
        )

    def draw_closed_polyline(self, points, layer_name):
        self.ensure_layer_exists(layer_name)
        polyline = self.model_space.AddPolyline(self.convert_points(points))
        polyline.Closed = True
        polyline.Layer = layer_name
        return polyline

    def draw_hatch(self, boundary_polyline, layer_name):
        hatch = self.model_space.AddHatch(0, "ANSI31", True)
        hatch.AppendOuterLoop(
            win32com.client.VARIANT(
                pythoncom.VT_ARRAY | pythoncom.VT_DISPATCH,
                (boundary_polyline,),
            )
        )
        hatch.Evaluate()
        hatch.Layer = layer_name
        return hatch

    def add_dimension(self, point_a, point_b, location_point, layer_name):
        dimension = self.model_space.AddDimAligned(
            self.convert_point(point_a),
            self.convert_point(point_b),
            self.convert_point(location_point),
        )
        dimension.Layer = layer_name
        return dimension

    def regenerate(self):
        self.document.Regen(True)

    def add_vertical_dimension(self, point_a, point_b, location_point, layer_name):
        angle = 1.57079632679  # 90 degrees (vertical)

        dimension = self.model_space.AddDimRotated(
            self.convert_point(point_a),
            self.convert_point(point_b),
            self.convert_point(location_point),
            angle
        )

        dimension.Layer = layer_name
        return dimension