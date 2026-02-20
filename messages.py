messages = ['hai there', 'omagaa', 'aight ill be okay']

def show_messages(*args):
    for message in args:
        print(message)

# show_messages()

sent_messages = []

def send_messages():
    for message in messages:
        sent_messages.append(message)


send_messages()

print(messages,sent_messages)