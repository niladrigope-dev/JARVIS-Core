from PIL import Image

SCREENSHOT_PATH = r"E:\Jarvis\workspace\screen.png"


def load_screenshot():
    image = Image.open(SCREENSHOT_PATH)
    print("Screenshot loaded successfully.")
    print("Size:", image.size)
    return image


if __name__ == "__main__":
    load_screenshot()