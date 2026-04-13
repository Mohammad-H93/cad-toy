import tkinter as tk
from tkinter import ttk
from main import draw_shape


def read_float(entry_widget):
    try:
        return float(entry_widget.get())
    except:
        return 0.0


def on_draw():
    parameters = {
        "leg_length": read_float(entry_leg_length),
        "head_height": read_float(entry_head_height),
        "head_horizontal_offset": read_float(entry_head_offset),
        "leg_thickness": read_float(entry_leg_thickness),
        "head_thickness": read_float(entry_head_thickness),
        "offset_mode": offset_mode_variable.get(),
    }

    draw_shape(parameters)


window = tk.Tk()
window.title("AutoCAD Shape Tool")
window.geometry("220x320")
window.resizable(False, False)

main_frame = ttk.Frame(window, padding=15)
main_frame.grid(row=0, column=0, sticky="nsew")


def add_row(label_text, row_index, default_value):
    label = ttk.Label(main_frame, text=label_text)
    label.grid(row=row_index, column=0, sticky="w", pady=5)

    entry = ttk.Entry(main_frame, width=15)
    entry.insert(0, default_value)
    entry.grid(row=row_index, column=1, pady=5)

    return entry


entry_leg_length = add_row("Leg Length", 0, "100")
entry_head_height = add_row("Head Height", 1, "60")
entry_head_offset = add_row("Head X", 2, "40")
entry_leg_thickness = add_row("Leg Thickness", 3, "20")
entry_head_thickness = add_row("Head Thickness", 4, "10")


ttk.Label(main_frame, text="Offset Mode").grid(row=5, column=0, sticky="w", pady=5)

offset_mode_variable = tk.StringVar(value="both")

offset_combo = ttk.Combobox(
    main_frame,
    textvariable=offset_mode_variable,
    values=["both", "positive", "negative"],
    state="readonly",
    width=12
)
offset_combo.grid(row=5, column=1, pady=5)


draw_button = ttk.Button(
    main_frame,
    text="Draw Shape",
    command=on_draw
)
draw_button.grid(row=6, column=0, columnspan=2, pady=15, ipadx=10, ipady=5)


window.mainloop()