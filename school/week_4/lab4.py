def parse_song(line):
	#line = "Sunrise 3:45"
	title, duration = line.split()
	minute, secs = duration.split(":")
	seconds = int(minute) * 60 + int(secs)
	return (title, seconds)

def to_text(seconds):
	#seconds = 185
	return f"{seconds // 60}:{seconds % 60:02d}"

def sort_songs(songs):
	# songs = [('Sunrise', 225), ('Ocean', 260)]
	return sorted(songs, key=lambda x:x[1], reverse=True)


n = int(input())

songs = [parse_song(input()) for i in range(n)]
# songs = [('Sunrise', 225), ('Ocean', 260)]
total = sum(songs[i][1] for i in range(n))

#sorting?? ne gerek var fonksiyona amk
sorted_songs = sort_songs(songs)

for i in range(n):
	# songs = [('Sunrise', 225), ('Ocean', 260)]
	title = sorted_songs[i][0]
	print(title, to_text(sorted_songs[i][1]))

print("Total:", total)

'''
4
Sunrise 3:45
Ocean 4:20
Paper 2:58
Lantern 3:12
'''