
from PIL import Image

def encrypt_image():
    image_path = input("Enter image file name: ")
    key = int(input("Enter encryption key (1-255): "))

    if not 1 <= key <= 255:
        print("Key must be between 1 and 255.")
        return

    try:
        image = Image.open(image_path).convert("RGB")
        pixels = image.load()

        for x in range(image.width):
            for y in range(image.height):
                r, g, b = pixels[x, y]

                pixels[x, y] = (
                    (r + key) % 256,
                    (g + key) % 256,
                    (b + key) % 256
                )

        image.save("encrypted_image.png")
        print("Image encrypted successfully!")

    except FileNotFoundError:
        print("Image file not found.")
    except Exception as error:
        print("Error:", error)


def decrypt_image():
    image_path = input("Enter encrypted image file name: ")
    key = int(input("Enter decryption key (1-255): "))

    if not 1 <= key <= 255:
        print("Key must be between 1 and 255.")
        return

    try:
        image = Image.open(image_path).convert("RGB")
        pixels = image.load()

        for x in range(image.width):
            for y in range(image.height):
                r, g, b = pixels[x, y]

                pixels[x, y] = (
                    (r - key) % 256,
                    (g - key) % 256,
                    (b - key) % 256
                )

        image.save("decrypted_image.png")
        print("Image decrypted successfully!")

    except FileNotFoundError:
        print("Image file not found.")
    except Exception as error:
        print("Error:", error)


print("===== IMAGE ENCRYPTION TOOL =====")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice: ")

if choice == "1":
    encrypt_image()
elif choice == "2":
    decrypt_image()
else:
    print("Invalid choice!")