emojis = {":)": "😊", ":(": '😒', ":D": "😂", "LOVE": '❤'}
msg = input(">")
new_msg = msg.split(" ")
op = ""

for i in new_msg:
    op += emojis.get(str(i).upper(), i) + " "
print(op)
