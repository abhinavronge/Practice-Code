
string='abcd'
x = 0
for i in range(len(string)):
    x += 1
    print(string[0:x])

for j in range(len(string)):
    x -= 1
    print(string[0:x])
