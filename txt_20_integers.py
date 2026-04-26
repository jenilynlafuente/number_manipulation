
input_file = open("numbers.txt", "r")

lines = input_file.readlines()

input_file.close()

even_file = open("even.txt", "w")
odd_file = open("odd.txt", "w")

for line in lines:
    number = int(line.strip())

    if number % 2 == 0:
        even_file.write(str(number) + "\n")
    else:
        odd_file.write(str(number) + "\n")

even_file.close()
odd_file.close()

print("Program finished.")