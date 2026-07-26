global_variable = ['Hello', 57, 'Global', 'Variable']

def try_global_variable():
    global_variable = 20
    print(global_variable)

print("Esta es la varible global sin ser afectada: ", global_variable)

try_global_variable()

