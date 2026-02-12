"""
M2C3 Python Assignment
"""

# Exercise 1: Create a string, number, list, and boolean, each stored in their own variable.
my_string = "hola mundo python"
my_number = 23
my_list = [1, 2, 3, 4]
my_bool = True

# Exercise 2: Use an index to grab the first 3 letters in your string, store that in a variable.
first_three_letters = my_string[:3]

# Exercise 3: Use an index to grab the first element from your list.
first_list_item = my_list[0]

# Exercise 4: Create a new number variable that adds 10 to your original number.
number_plus_ten = my_number + 10

# Exercise 5: Use an index to get the last element in your list.
last_list_item = my_list[-1]

# Exercise 6: Use split to transform the following string into a list.
names = "harry,alex,susie,jared,gail,conner"
names_list = names.split(",")

# Exercise 7: Get the first word from your string using indexes. Use the upper function to transform
# the letters into uppercase. Create a new string that takes the uppercase word and the rest of the
# original string.
first_space_index = my_string.find(" ")
first_word = my_string[:first_space_index]
first_word_upper = first_word.upper()
rest_of_string = my_string[first_space_index:]
updated_string = first_word_upper + rest_of_string

# Exercise 8: Use string interpolation to print out a sentence that contains your number variable.
print(f"Mi numero original es {my_number} y con +10 es {number_plus_ten}.")

# Exercise 9: Print "hello world".
print("hello world")

# Extra: String with "Hola", find/select it, and replace with "adiós".
cadena = "Hola, estoy aprendiendo Python"
indice_hola = cadena.find("Hola")
seleccion_hola = cadena[indice_hola:indice_hola + len("Hola")]

cadena_reemplazada = cadena.replace("Hola", "adiós")

# Optional prints to show results
print(seleccion_hola)
print(cadena_reemplazada)
