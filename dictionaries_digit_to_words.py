num_list = {'1': "one", '0': "zero", '2': "Two", '3': "Three", '4': "Four", '5': "Five", '6': "Six", '7': "Seven",
            '8': "Eight", '9': "Nine"}
numbers_in_digits = input("Phone: ")
op = ""
for i in numbers_in_digits:
    op += (num_list.get(i, "!")) + " "
print(op)
