def print_second_per_day(days=1):
    h = 24 * days
    m = h * 60
    s = m * 60
    return s

def area_of_disk(radius):
    '''Help on function
    area_of_disk(number) -> number
    Return area of disk by radius
    '''
    return 3.14 * radius ** 2

def area_of_ring(outer, inner):
    return area_of_disk(outer) - area_of_disk(inner)

help(area_of_disk)