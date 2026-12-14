def process_lines(line):    
    convert_line = []
    convert_line = line.strip().split(",")
    try:
        city = convert_line[0].strip()
        name = convert_line[1].strip()
        point = convert_line[2].strip()
        exam = convert_line[3].strip()
        return (city, name, point, exam)
    except ValueError:
        return ("Invalid")
    except TypeError:
        return ("Invalid")
    except ZeroDivisionError:
        return ("Invalid")
    except IndexError:
        return ("Invalid")


student_info = []
infile = open("student_list.txt", "r")
#return a tuple for each line and record clean data into a list.
student_info += [process_lines(line) for line in infile]
infile.close()
print(student_info)

#then filter valid recordings, calculate average of cities
