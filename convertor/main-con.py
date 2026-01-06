import FreeSimpleGUI as GUI

layout = [
    [GUI.Text("Enter feet:"), GUI.Input()],
    [GUI.Text("Enter inches:"), GUI.Input()],
    [GUI.Button("Convert"), GUI.Button("Exit")]
]

window = GUI.Window("Converter", layout)

while True:
    event, values = window.read()

    if event in (GUI.WINDOW_CLOSED, "Exit"):
        break

    if event == "Convert":
        try:
            feet = float(values[0])
            inches = float(values[1])

            cm = feet * 30.48 + inches * 2.54

            GUI.popup(f"Result: {cm:.2f} cm")

        except ValueError:
            GUI.popup_error("Please enter valid numbers!")

window.close()
