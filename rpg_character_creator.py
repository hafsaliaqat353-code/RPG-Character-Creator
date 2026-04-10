import random

full_dot = '●'
empty_dot = '○'
            # Caesar funtion for name
def caesar(text,shift, encrypt=True):
    if not isinstance(shift,int):
        return 'Shift must  be an integer value.'
    if not isinstance(text,str):
        return "Text must be an alphabet form Aa to Zz"
    if shift < 1 or shift > 25:
        return 'Shift must be between 1 and 25.'
    if not encrypt:
        shift = -shift
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet =  alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text
             # Character Logic
def create_character(character_name,strength,intelligence,charisma):
    if not isinstance(character_name,str):
        return "The character name should be a string"
    if character_name == '':
        return "The character should have a name"
    if len(character_name) > 10:
        return "The character name is too long"
    if " " in character_name:
        return "The character name should not contain spaces"
    if not isinstance(strength,int) or not isinstance(intelligence,int) or not isinstance(charisma,int):
        return "All stats should be integers"
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    if strength > 10 or intelligence > 10 or charisma > 10:
        return "All stats should be no more than 10"
    if  not strength + intelligence + charisma == 18:
        return "Reroll again"
    line_1 = character_name
    line_2 = "STR " + (full_dot * strength) +(empty_dot * (10 - strength))
    line_3 = "INT " + (full_dot * intelligence) + (empty_dot * (10 - intelligence))
    line_4 = "CHA " + (full_dot * charisma) + (empty_dot * (10 - charisma))
    return line_1 + "\n" + line_2 + "\n" + line_3 + "\n" + line_4

def roll_stats():
    while True:
        str_stat = random.randint(1, 10)
        int_stat = random.randint(1, 10)
        cha_stat = random.randint(1, 10)
        if str_stat + int_stat + cha_stat == 18:
           print(f"Rolled: STR {str_stat} | INT {int_stat} | CHA {cha_stat}")
           print("(High STR = Warrior | High INT = Mage | High CHA = Bard)")
           again = input("Reroll? (y/n): ")
           if again == "n":               # if y, loop continues and rerolls
                return str_stat, int_stat, cha_stat         
            
            # Main Flow
def main():
    while True:
        name = input("Enter character name: ")
        if len(name) > 10:
            print("Name is too long, try again")
        elif " " in name:
            print("No spaces allowed, try again")
        elif name == '':
            print("Name cannot be empty, try again")
        else:
            break  # valid, exit loop
    key = random.randint(1,25)
    secret_name = caesar(name, key)
    strength, intelligence, charisma = roll_stats()
    result = create_character(name, strength, intelligence, charisma)
    print("=" * 25)
    print("  CHARACTER SHEET")
    print("=" * 25)
    print(result)
    print("Secret Name:"+ secret_name)
    print("(Decrypt it if you dare... key is between 1-25)")
    print("== CHARACTER CREATED ==")
if __name__ == "__main__":
    main()

    
