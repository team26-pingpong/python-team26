from rectangle import Rectangle
import tkinter as t

class RoomApp():
    def __init__(self):
        window = t.Tk()
        window.title("RoomApp")

        # both of list and scroll should span same amount of row/column
        # if there is not enough object in listbox, scroll bar wouldnt be visible.
        self._room_list = t.StringVar()
        self._current = t.StringVar()
        self._width = t.StringVar()
        self._height = t.StringVar()
        self._area = t.StringVar()
        self._perimeter = t.StringVar()
        self._number_of_rooms = t.StringVar()  

        self._room_dictionary = {}
        self.get_rooms("rooms.txt")

        self._room_listbox = t.Listbox(window, width=15, height=8, listvariable=self._room_list)
        self._room_listbox.grid(padx=(5,0), pady=(5,5), row=0, column=0, rowspan=5)

        y_scroll = t.Scrollbar(window, orient="vertical", command=self._room_listbox.yview)
        y_scroll.grid(padx=(0,15), pady=(5,5), sticky="NS", row=0, column=1, rowspan=5)

        self._room_listbox["yscrollcommand"] = y_scroll.set

        # use bind for list selection operation
        self._room_listbox.bind("<<ListboxSelect>>", self.display_current_room)
        # labels and read only entrys.
        # column=2 is the place of labels
        current_label = t.Label(window, text="Current:", relief="ridge")
        width_label = t.Label(window, text="Width:", relief="ridge")
        height_label = t.Label(window, text="Height:", relief="ridge")
        area_label = t.Label(window, text="Area:", relief="ridge")
        perimeter_label = t.Label(window, text="Perimeter:", relief="ridge")
        number_of_rooms_label = t.Label(window, text="Number\nof\nRooms", relief="sunken")


        current_label.grid(padx=(15,5), pady=(5,5), sticky="E", row=0 ,column=2)
        width_label.grid(padx=(15,5), pady=(5,5), sticky="E", row=1 ,column=2)
        height_label.grid(padx=(15,5), pady=(5,5), sticky="E", row=2 ,column=2)
        area_label.grid(padx=(15,5), pady=(5,5), sticky="E", row=3 ,column=2)
        perimeter_label.grid(padx=(15,5), pady=(5,5), sticky="E", row=4 ,column=2)
        number_of_rooms_label.grid(padx=(5,0), pady=(0,5), sticky="W", row=5 ,column=0, rowspan=3)

        # column=3 is the place of entrys(readonly)

        current_entry = t.Entry(window, state="readonly", width=10, textvariable=self._current)
        width_entry = t.Entry(window, state="readonly", width=10, textvariable=self._width)
        height_entry = t.Entry(window, state="readonly", width=10, textvariable=self._height)
        area_entry = t.Entry(window, state="readonly", width=10, textvariable=self._area)
        perimeter_entry = t.Entry(window, state="readonly", width=10, textvariable=self._perimeter)
        number_of_rooms_entry = t.Entry(window, textvariable=self._number_of_rooms, state="readonly", width=3)

        current_entry.grid(padx=(0,10), pady=(5,0), sticky="W", row=0, column=3)
        width_entry.grid(padx=(0,10), pady=(5,0), sticky="W", row=1, column=3)
        height_entry.grid(padx=(0,10), pady=(5,0), sticky="W", row=2, column=3)
        area_entry.grid(padx=(0,10), pady=(5,0), sticky="W", row=3, column=3)
        perimeter_entry.grid(padx=(0,10), pady=(5,5), sticky="W", row=4, column=3)
        number_of_rooms_entry.grid(padx=(0,15), sticky="E", row=6 ,column=0)        

        # next, make "add" button.
        
        window.mainloop()

    def get_rooms(self, file):
        room_name_list = []
        # python 3.6 supports with open(). It is a safer version of infile open() in terms of utf-8 and file safety. 
        with open(file, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                # line.strip will return "", i.e emtpy string, if there is nothing in the line except \n, \t or spaces.
                if not line.strip():
                    # once if statement and continue works, python create a new cycle (skips line). thus, following lines after continue wouldnt be executed by python.  
                    continue
                try:
                    name, width, height = line.strip().split(",")
                    self._room_dictionary[name] = Rectangle(float(width), float(height))
                except ValueError as error:
                    print(f"Line {line_num} is invalid: {error}")
                except TypeError as error:
                    print(f"Line {line_num} is invalid: {error}")
        for key in self._room_dictionary.keys():
            # save room data: value equal to address of a rectangle object. for example: after we use value.get_width(), it will get width value of our rectangle
            # we need to use a list for listbox
            room_name_list.append(key)
        # we used dictionary and list because we want to display room names on listbox. after user selects a room name in a list, we will use its selection to get room parameters from our dictionary.
        # dictioanary helps us build a bridge between room names and their parameters.
        # also it wil be more easier to add new room and its parameters to our application by using dictionary bridge.
        self._room_list.set(room_name_list)
        num_rooms = len(room_name_list)
        self._number_of_rooms.set(str(num_rooms))

    def display_current_room(self, event):
        if not self._room_listbox.curselection(): 
            return
        room_name = self._room_listbox.get(self._room_listbox.curselection())        
        # we use room name as a key. then we get value one by one.
        self._current.set(room_name)
        self._width.set(self._room_dictionary[room_name].get_width())
        self._height.set(self._room_dictionary[room_name].get_height())
        self._area.set(self._room_dictionary[room_name].get_area())
        self._perimeter.set(self._room_dictionary[room_name].get_perimeter())


RoomApp()