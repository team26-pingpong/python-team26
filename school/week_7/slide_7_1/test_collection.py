from rectangle import Rectangle
import tkinter as t

class RoomApp():
    def __init__(self):
        window = t.Tk()
        window.title("Room App")

        # both of list and scroll should span same amount of row/column
        # if there is not enough object in listbox, scroll bar wouldnt be visible.
        self._room_list = t.StringVar()
        listbox_room = t.Listbox(window, width=10, height=8, listvariable=self._room_list)
        listbox_room.grid(padx=(5,0), pady=(5,5), row=0, column=0, rowspan=5)

        y_scroll = t.Scrollbar(window, orient="vertical", command=listbox_room.yview)
        y_scroll.grid(padx=(0,15), pady=(5,5), sticky="NS", row=0, column=1, rowspan=5)

        listbox_room["yscrollcommand"] = y_scroll.set

        self._text_for_button = t.StringVar()
        display_button = t.Button(window, text=self._text_for_button)
        window.mainloop()
    def upload_file(self, file):
        room_list = []
        infile = open(file, "r")
        room_list = [line.strip() for line in infile if line.strip()]
        infile.close()
        rect_dict = {}
        for room in room_list:
            name, w, h = room.split(",")
            rect_dict[name] = Rectangle(int(w), int(h))
        self._room_list.set()



RoomApp()