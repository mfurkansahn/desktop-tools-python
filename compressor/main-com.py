import FreeSimpleGUI as GUI
import zipfile
import os

layout = [
    [GUI.Text("Select files to compress:"),
     GUI.Input(),
     GUI.FilesBrowse("Choose")],

    [GUI.Text("Select destination folder:"),
     GUI.Input(),
     GUI.FolderBrowse("Choose")],

    [GUI.Button("Compress"), GUI.Button("Exit")]
]

window = GUI.Window("File Compressor", layout)

while True:
    event, values = window.read()

    if event in (GUI.WINDOW_CLOSED, "Exit"):
        break

    if event == "Compress":
        files = values[0]     # ilk Input (dosyalar)
        folder = values[1]    # ikinci Input (klasör)

        if not files or not folder:
            GUI.popup_error("Please select files and destination folder!")
            continue

        file_list = files.split(";")

        # İlk seçilen dosyanın adı (uzantısız)
        first_file = os.path.basename(file_list[0])
        file_name_only = os.path.splitext(first_file)[0]

        zip_name = f"compressed_files ({file_name_only}).zip"
        zip_path = os.path.join(folder, zip_name)

        try:
            with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
                for file in file_list:
                    if os.path.isfile(file):
                        zipf.write(file, arcname=os.path.basename(file))

            GUI.popup(
                "Success",
                f"Compression completed!\n\nZIP created at:\n{zip_path}"
            )

        except Exception as e:
            GUI.popup_error("Compression Error", str(e))

window.close()
