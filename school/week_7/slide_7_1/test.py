from rectangle import Rectangle

def get_rooms(file):
    room_dictionary = {}
    # python 3.6 supports with open(). It is a safer version of infile open() in terms of utf-8 and file safety. 
    with open(file, "r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, start=1):
            # line.strip will return "", i.e emtpy string, if there is nothing in the line except \n, \t or spaces.
            if not line.strip():
                # once if statement and continue works, python create a new cycle (skips line). thus, following lines after continue wouldnt be executed by python.  
                continue
            try:
                name, width, height = line.strip().split(",")
                room_dictionary[name] = Rectangle(float(width), float(height))
            except ValueError as error:
                print(f"Line {line_num} is invalid: {error}")
            except TypeError as error:
                print(f"Line {line_num} is invalid: {error}")
    return room_dictionary            
bla = get_rooms("rooms.txt")
bla_2 = []
for key, value in bla.items():
    bla_2.append((key, value))
print(bla_2)