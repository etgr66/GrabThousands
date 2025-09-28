import urllib.request

# Download archival results of Mini Lotto and save them to "lotto.txt"
with urllib.request.urlopen('http://www.mbnet.com.pl/el.txt') as fhand, open("lotto.txt", "w") as downloaded_file:
    for line in fhand:
        line = line.decode().strip()
        downloaded_file.write(line + '\n')


# Ask user how many numbers should be displayed
while True:
    how_many = input('How many of the least frequently drawn numbers do you want to see: ')
    try:
        how_many = int(how_many)
        if how_many not in range(1, 43):
            print('You entered a number outside the valid range <1-42>', '\n')
            continue
    except ValueError:
        print('This is not an integer, enter a number from 1 to 42', '\n')
        continue
    else:
        break


# Filter data and save drawn numbers to "data.txt"
with open('lotto.txt', 'r') as lotto:
    lines = lotto.readlines()

with open('data.txt', 'w') as data:
    for line in lines:
        parts = line.split(' ')
        if len(parts) > 2:
            data.write(parts[2] + '\n')


def get_bad_numbers(lines):
    """
    Retrieve numbers from the last two lottery draws.

    Args:
        lines (list[str]): List of lines from the source file.

    Returns:
        list[int]: Numbers drawn in the last two draws.
    """
    bad_numbers = []
    for line in lines[-2:]:
        parts = line.split()
        if len(parts) > 2:
            numbers = parts[2].split(',')
            bad_numbers.extend([int(num) for num in numbers])
    return bad_numbers


def show_bad_numbers(bad_numbers):
    """
    Print the numbers from the last two draws in red.

    Args:
        bad_numbers (list[int]): Numbers from the last two draws.
    """
    bad_numbers = sorted(bad_numbers)
    bad_numbers_red = "\033[91m" + " ".join(map(str, bad_numbers)) + "\033[0m"
    print(f'In the last 2 draws the following numbers appeared:\n{bad_numbers_red}')


def count_numbers(filename, bad_numbers, how_many):
    """
    Count how many times each number has been drawn in history.

    Args:
        filename (str): Path to file containing numbers.
        bad_numbers (list[int]): Numbers from the last 2 draws.
        how_many (int): How many of the least frequent numbers to display.
    """
    drawn_numbers = {}
    with open(filename) as data:
        for line in data:
            digits = line.strip().split(',')
            for digit in digits:
                digit = digit.strip()
                if digit:
                    drawn_numbers[digit] = drawn_numbers.get(digit, 0) + 1

    # Sort numbers from least to most frequently drawn
    sorted_list = sorted((value, key) for key, value in drawn_numbers.items())

    for value, key in sorted_list[:how_many]:
        if int(key) in bad_numbers:
            print(f"{value} \033[91m{key}\033[0m")
        else:
            print(value, key)


# Start program
bad_numbers = get_bad_numbers(lines)
show_bad_numbers(bad_numbers)

print('\n', 'Since 1979 the least frequently drawn', how_many, 'numbers are:', sep='')
count_numbers('data.txt', bad_numbers, how_many)


# User’s interactive prediction
while True:
    chosen = []
    my_number = input('Choose the first number to mark, or press ENTER to quit: ')
    if my_number == '':
        break
    else:
        my_number = int(my_number)
        chosen.append(my_number)

        # Save draws containing the chosen number into "results.txt"
        with open('data.txt', 'r') as data, open('results.txt', 'w') as results:
            for line in data:
                if str(my_number) in line.strip().split(','):
                    results.write(line)

        print('The least frequent numbers together with', my_number, 'were:')
        count_numbers('results.txt', bad_numbers, how_many)

        # Ask user to pick 4 more numbers
        for i in range(4):
            your_choice = int(input('Enter your chosen number: '))
            chosen.append(your_choice)

        print('\n', 'You chose the following numbers: ', chosen)
        all_lists = [chosen]


        def table(p):
            """
            Display a 6x7 table (numbers 1-42), with chosen numbers marked.

            Args:
                p (list[str|int]): Numbers or markers for the board.
            """
            print("\n\t", p[1], "", p[8], "|", p[15], p[22], "|", p[29], p[36])
            print("\t", p[2], "", p[9],  "|", p[16], p[23], "|", p[30], p[37])
            print("\t", p[3], p[10], "|", p[17], p[24], "|", p[31], p[38])
            print("\t", "---------------------")
            print("\t", p[4], p[11], "|", p[18], p[25], "|", p[32], p[39])
            print("\t", "---------------------")
            print("\t", p[5], p[12], "|", p[19], p[26], "|", p[33], p[40])
            print("\t", p[6], p[13], "|", p[20], p[27], "|", p[34], p[41])
            print("\t", p[7], p[14], "|", p[21], p[28], "|", p[35], p[42])


        def color_red(text):
            """Return text formatted in red color."""
            return f"\033[31m{text}\033[0m"


        # Display table with chosen numbers marked
        for i in all_lists:
            p = list(range(43))  # numbers 0–42, but we will use 1–42
            for ele in i:
                if ele in p:
                    p[ele] = color_red("X" if ele < 10 else " X")
            table(p)
