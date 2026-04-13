from geometry_utils import build_outline_points
from geometry_utils import build_skeleton_points
from cad_adapter import CadAdapter


DRAWING_LAYER_NAME = "0"


def draw_shape(shape_parameters):
    base_point, joint_point, head_point = build_skeleton_points(
        shape_parameters["leg_length"],
        shape_parameters["head_height"],
        shape_parameters["head_horizontal_offset"],
    )

    outline_points, key_points = build_outline_points(
        base_point,
        joint_point,
        head_point,
        shape_parameters["leg_thickness"],
        shape_parameters["head_thickness"],
        shape_parameters["offset_mode"],
    )

    cad = CadAdapter()
    cad.clear_layer(DRAWING_LAYER_NAME)

    polyline = cad.draw_closed_polyline(outline_points, DRAWING_LAYER_NAME)
    cad.draw_hatch(polyline, DRAWING_LAYER_NAME)

    right_x = max(
        point[0] for point in outline_points
    )

    offset_distance = 10

    cad.add_vertical_dimension(
        base_point,
        joint_point,
        (right_x + offset_distance, (base_point[1] + joint_point[1]) / 2),
        DRAWING_LAYER_NAME
    )

    cad.add_vertical_dimension(
        joint_point,
        key_points["head_positive"],
        (right_x + offset_distance + 20, (joint_point[1] + head_point[1]) / 2),
        DRAWING_LAYER_NAME
    )

    cad.add_dimension(
        key_points["leg_positive"],
        key_points["leg_negative"],
        (base_point[0] - 30, base_point[1]-30),
        DRAWING_LAYER_NAME,
    )

    cad.add_dimension(
        key_points["head_positive"],
        key_points["head_negative"],
        (head_point[0], head_point[1] + 30),
        DRAWING_LAYER_NAME,
    )

    cad.regenerate()


def main():
    parameters = {
        "leg_length": 100.0,
        "head_height": 60.0,
        "head_horizontal_offset": 40.0,
        "leg_thickness": 20.0,
        "head_thickness": 10.0,
        "offset_mode": "both",
    }

    draw_shape(parameters)


if __name__ == "__main__":
    main()