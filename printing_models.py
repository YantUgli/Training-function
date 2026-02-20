import printing_functions
from messages import show_messages
from city import city_country as city
import shirt as sh
from sandwiches import *

# call function dari berbagai file a.k.a module
print('ini printing function')
printing_functions.menerima('ini adlaah pesan saya pakai import')

print('ini show messages')
messages = ['hai there', 'omagaa', 'aight ill be okay']
show_messages(messages)

city('Santiago', 'Chilie')

sh.makeShirt(size = 40, text = 'nusantara pride')

make_sandwich('ayam', 'sayur', 'kecap', 'saos')
