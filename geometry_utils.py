import math


def calculate_unit_normal(start_point, end_point):
    delta_x = end_point[0] - start_point[0]
    delta_y = end_point[1] - start_point[1]

    segment_length = math.hypot(delta_x, delta_y)
    if segment_length == 0:
        raise ValueError("invalid segment")

    normal_x = -delta_y / segment_length
    normal_y = delta_x / segment_length

    return normal_x, normal_y


def apply_offset(point, normal_vector, distance):
    return (
        point[0] + normal_vector[0] * distance,
        point[1] + normal_vector[1] * distance,
    )


def create_line_equation(point_a, point_b):
    a_value = point_b[1] - point_a[1]
    b_value = point_a[0] - point_b[0]
    c_value = a_value * point_a[0] + b_value * point_a[1]

    return a_value, b_value, -c_value


def find_intersection(line_one, line_two):
    a1, b1, c1 = line_one
    a2, b2, c2 = line_two

    determinant = a1 * b2 - a2 * b1
    if abs(determinant) < 1e-9:
        raise ValueError("parallel lines")

    x_value = (b2 * (-c1) - b1 * (-c2)) / determinant
    y_value = (a1 * (-c2) - a2 * (-c1)) / determinant

    return x_value, y_value


def calculate_offset_distances(total_thickness, offset_mode):
    if offset_mode == "both":
        return total_thickness / 2.0, -total_thickness / 2.0

    if offset_mode == "positive":
        return total_thickness, 0.0

    if offset_mode == "negative":
        return 0.0, -total_thickness

    raise ValueError("invalid offset mode")


def build_skeleton_points(leg_length, head_height, head_horizontal_offset):
    base_point = (0.0, 0.0)
    joint_point = (0.0, float(leg_length))
    head_point = (
        float(head_horizontal_offset),
        float(leg_length) + float(head_height),
    )

    return base_point, joint_point, head_point


def build_outline_points(
    base_point,
    joint_point,
    head_point,
    leg_thickness,
    head_thickness,
    offset_mode,
):
    leg_positive_offset, leg_negative_offset = calculate_offset_distances(
        leg_thickness, offset_mode
    )
    head_positive_offset, head_negative_offset = calculate_offset_distances(
        head_thickness, offset_mode
    )

    leg_normal_vector = calculate_unit_normal(base_point, joint_point)
    head_normal_vector = calculate_unit_normal(joint_point, head_point)

    leg_base_positive = apply_offset(base_point, leg_normal_vector, leg_positive_offset)
    leg_base_negative = apply_offset(base_point, leg_normal_vector, leg_negative_offset)

    leg_joint_positive = apply_offset(joint_point, leg_normal_vector, leg_positive_offset)
    leg_joint_negative = apply_offset(joint_point, leg_normal_vector, leg_negative_offset)

    head_joint_positive = apply_offset(joint_point, head_normal_vector, head_positive_offset)
    head_joint_negative = apply_offset(joint_point, head_normal_vector, head_negative_offset)

    head_end_positive = apply_offset(head_point, head_normal_vector, head_positive_offset)
    head_end_negative = apply_offset(head_point, head_normal_vector, head_negative_offset)

    leg_positive_line = create_line_equation(leg_base_positive, leg_joint_positive)
    leg_negative_line = create_line_equation(leg_base_negative, leg_joint_negative)

    head_positive_line = create_line_equation(head_joint_positive, head_end_positive)
    head_negative_line = create_line_equation(head_joint_negative, head_end_negative)

    joint_positive = find_intersection(leg_positive_line, head_positive_line)
    joint_negative = find_intersection(leg_negative_line, head_negative_line)

    outline_points = [
        leg_base_positive,
        joint_positive,
        head_end_positive,
        head_end_negative,
        joint_negative,
        leg_base_negative,
        leg_base_positive,
    ]

    key_points = {
        "base_point": base_point,
        "joint_point": joint_point,
        "head_point": head_point,
        "leg_positive": leg_base_positive,
        "leg_negative": leg_base_negative,
        "head_positive": head_end_positive,
        "head_negative": head_end_negative,
    }

    return outline_points, key_points