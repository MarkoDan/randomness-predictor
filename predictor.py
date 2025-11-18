import random

def main():
    print("Please provide AI some data to learn...")
    print("The current data length is 0, 100 symbols left")
    minimum_len = 100
    data = ""
    while len(data) <= minimum_len:
        print("Print a random string containing 0 or 1:")
        user_input = input()
        for char in user_input:
            if char == "0" or char == "1":
                data += char

        if len(data) >= 100:
            print("Final data string: ")
            break
        else:
            print(f"Current data length is {len(data)}, {minimum_len - len(data)} symbols left")

    print(data)

    print("""
        You have $1000. Every time the system successfully predicts your next press, you lose $1.
        Otherwise, you earn $1. Print "enough" to leave the game. Let's go!
    """)


    triad_counts = triad_numbers(data)
    balance = 1000


    while True:
        print("Print a random string containing 0 or 1:")
        input_string = input()
        if input_string == "enough":
            print("Game over!")
            break
        if not all(c in "01" for c in input_string):
            continue
        else:
            data = input_string
            balance = predict_input(triad_counts, data, balance)



def triad_numbers(data):
    triads = ["000", "001", "010", "011", "100", "101", "110", "111"]

    slice_list = []

    triad_counts = {}
    i = 0
    while i < len(data) -3:
        slice_list.append(data[i:i+4])
        i+= 1

    count_zeros = 0
    count_ones = 0
    for triad in triads:
        for part in slice_list:
            if triad == part[0:3]:
                if part[-1:] == "0":
                    count_zeros += 1
                elif part[-1:] == "1":
                    count_ones += 1
        triad_counts[triad] = (count_zeros, count_ones)
        count_zeros = 0
        count_ones = 0

    return triad_counts

def predict_input(triad_counts, data, balance):

    if len(data) < 4:
        return balance

    guessed_string = ""
    slice_list = []
    i = 0
    while i < len(data) - 3:
        slice_list.append(data[i:i + 3])
        i += 1

    for triad in slice_list:
        if triad in triad_counts:
            zeros, ones = triad_counts[triad]
            if zeros > ones:
                guessed_string += "0"
            elif ones > zeros:
                guessed_string += "1"
            else:
                rand = str(random.choice([0, 1]))
                guessed_string += rand

    print("predictions:")
    print(guessed_string)

    real_input = data[3:]
    n = 0
    m = len(guessed_string)
    for i in range(m):
        if real_input[i] == guessed_string[i]:
            n += 1
            balance -= 1
        else:
            balance += 1

    value = float((n / m) * 100)
    accuracy = round(value, 2)

    print(f"Computer guessed {n} out of {m} symbols right ({accuracy} %)")
    print(f"Your balance is now ${balance}")

    return balance




if __name__ == '__main__':
    main()