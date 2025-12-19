import numpy as np
from PIL import Image

# ---- IGNORE THIS PART -----------------------------------------
def load_image(filename, new_width=140):
    image = Image.open(filename)
    width, height = image.size
    aspect_ratio = height/width
    new_height = aspect_ratio * new_width * 0.45
    return np.array(image.resize((new_width, int(new_height))))
# ---- IGNORE THIS PART -----------------------------------------


def min_max_scaling(array):
    # aus Aufgabe 1 kopieren, wenn fertig und funktionsfähig
    pass

def get_numpy_array_infos(array):
    # aus Aufgabe 1 kopieren, wenn fertig und funktionsfähig
    pass


def image_to_grayscale(image):
    return np.array(image).mean(axis=2)


def image_to_ascii(image):
    chars = ["@", "B", "&", "#", "S", "$", "%", "p", "o", "*", "!", ";", ":", ".", " "]
    num_chars = len(chars)
    
    ascii_zeilen = []
    
    for zeile in image:
        neue_text_zeile = ""  
    
        for pixel_wert in zeile:
            index = int(pixel_wert * num_chars)
            
            if index >= num_chars:
                index = num_chars - 1
            
            neue_text_zeile += chars[index]
            
    
        ascii_zeilen.append(neue_text_zeile)
    image_ascii = "\n".join(ascii_zeilen)
    
    return image_ascii


# Die Bilddatei muss im gleichen Ordner wie das Pythonskript sein
filename = "bike.png"
# Das Bild wird in die Variable image als NumPy-Array geladen 
image = load_image(filename)

def get_numpy_array_infos2(array):
    print(f"dtype: {array.dtype}")
    print(f"size: {array.size}")
    print(f"shape: {array.shape}")
    print(f"min: {np.min(array)}")
    print(f"max: {np.max(array)}")


get_numpy_array_infos2(image)

image = image_to_grayscale(image)

def min_max_scaling2(array):
     return (array - np.min(array)) / (np.max(array) - np.min(array))

image = min_max_scaling2(image)

get_numpy_array_infos2(image)
print(image)

print(image_to_ascii(image))