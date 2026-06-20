def emoji_converter(msg):

    emojis = {":)": "😊", ":(": '😒', ":D": "😂", "LOVE": '❤'}
    new_msg = msg.split(" ")
    op = ""

    for i in new_msg:
        op += emojis.get(i.upper(), i) + " "
    return op


print(emoji_converter(input(">")))
