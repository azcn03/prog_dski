import numpy as np

# def get_numpy_array_infos(array):
#     print(f"dtype: {array.dtype}")
#     print(f"size: {array.size}")
#     print(f"shape: {array.shape}")
#     print(f"min: {np.min(array)}")
#     print(f"max: {np.max(array)}")

# def min_max_scaling(array):
#     return (array - np.min(array)) / (np.max(array) - np.min(array))



# array_as_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# my_first_numpy_array = np.array(array_as_list)
# for line in my_first_numpy_array:
#     print(line)

# my_sec_numpy_array = np.ones((2,3), np.int8)
# for line in my_sec_numpy_array:
#     print(line)


# my_third_numpy_array = np.eye(3, dtype=np.int8)
# for line in my_third_numpy_array:
#     print(line)

# my_fourth_numpy_array = np.full((3,3), 5)
# for line in my_fourth_numpy_array:
#     print(line)


# my_fifth_numpy_array = np.arange(1,128,2)

# my_fifth_numpy_array = my_fifth_numpy_array.reshape((8,8))

# print(my_fifth_numpy_array)
# get_numpy_array_infos(my_fifth_numpy_array)
# normed_array = min_max_scaling(my_fifth_numpy_array)

# for line in normed_array:
#     print(line)
    
# print(f"Alle Koeffizienten {np.mean(my_first_numpy_array)}")
# print(f"Zeilenelemente {np.mean(my_first_numpy_array,1)}")
# print(f"Spaltenelemente {np.mean(my_first_numpy_array,0)}")

#########################Aufgabe 2##############################

def image_to_gray_scale(array):
    greyscale_array = array
    greyscale_array[0] = array[0]
    greyscale_array[1] = array[1]
    greyscale_array[2] = np.mean(array,2)
    return greyscale_array 

