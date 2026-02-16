from assets.colors import Color, reset_color

color = Color()


@reset_color
def show_logo() -> None:
    with open('assets/logo.logo', 'r') as file:
        print(f"{color.CYAN}{color.BOLD}{file.read()}\n\n")


def logo(func):
    def wrapper(*args, **kwargs):
        show_logo()
        result = func(*args, **kwargs)
        return result
    return wrapper