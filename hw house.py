def get_house_color():
    return "белый"


def get_house_material():
    return "кирпич"


def get_house_size():
    return "большой"


def print_house_info(color, material, size):
    print("Цвет дома:", color)
    print("Материал дома:", material)
    print("Размер дома:", size)


def build_house():
    color = get_house_color()
    material = get_house_material()
    size = get_house_size()

    print_house_info(color, material, size)


build_house()
