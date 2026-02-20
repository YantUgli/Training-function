def make_album(artisName, albumName, songs):
    album = {
        'artist':artisName,
        'title' : albumName,
        'songs' : songs
    }

    return album

# album = make_album('coldplay', 'parachutes', 20)
# album2 = make_album('adele', 'money', 90)


# print(album)
# print(album2)
print('(ketik exit untuk keluar)')

active = True
while active:
    artisname = input('input artist name = ')
    albumname = input('input album name = ')
    if artisname == 'exit' or albumname == 'exit':
        print('kamu telah keluar dari pembuatan album')
        active = False
        break
    song = int(input('input jumlah lagu = '))



    result = make_album(artisname, albumname, song) 
    print(result)
    
