# def fn(*params):
#     print(type(params)) # <class 'tuple'>

def fn(*params):
    for i in params:
        print(i)

fn(1, 2, 3, 4, 5)