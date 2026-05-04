def fn(**params):
    print(type(params)) # <class 'dict'>
    for p, m in params.items():
        print(p, m)

fn(John=100, Mike=200, Pete=300)