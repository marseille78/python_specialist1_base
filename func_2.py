x = 10

def fn():
    global x
    print(x)
    x = 20
    # print(x)

print(x)
fn()
print(x)