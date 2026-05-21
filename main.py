import random

with open("data.txt", "r") as f:
    input_file = f.readlines()

positioned_words = []
wrong_words = []

def generate_guess():
    return list(random.choice(input_file))
        
def inteligent_try():

    value = 0
    while value <= len(positioned_words) and len(positioned_words) != 0:
        value = 0
        random_item = generate_guess()

        for char in positioned_words:
            for item in random_item:
                if item == char:
                    value += 1

    print("Try: " + str(random_item))

    return random_item

def intelligent_try_v2():
    global wrong_words, positioned_words

    random_item = generate_guess()

    is_accepted_value = 0
    length_of_positioned_words = len(positioned_words)

    can_use = False

    while is_accepted_value <= length_of_positioned_words and length_of_positioned_words != 0 and can_use == False:
        random_item = generate_guess()
        is_accepted_value = 0

        for char in positioned_words:
            append_wrong_word = True
            for item in random_item:
                if item == char:
                    is_accepted_value += 1
                    is_positioned_word = True
                    append_wrong_word = False
                    break
                else:
                    is_positioned_word = False

            if append_wrong_word and is_positioned_word == False:
                print("Appending: " + (char))   
                wrong_words.append(char)
        
        for char in wrong_words:
            for item in random_item:
                if item == char:
                    can_use = False
                    break
                else:
                    can_use = True
    
        if can_use == False:
            input_file.remove("".join(random_item))
    
        wrong_words = list(set(wrong_words))   

        for items in wrong_words:
            for chars in positioned_words:
                if chars == items:
                    wrong_words.remove(items)
        
    print("Try " + str(random_item))
    return random_item

wrong_words = ["w", "x", "y"]
positioned_words = ["o", "p"]

intelligent_try_v2()

print("Wrong words: " + str(wrong_words))
print("positioned_words: " + str(positioned_words))