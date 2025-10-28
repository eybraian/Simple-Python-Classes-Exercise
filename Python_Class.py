class Character:
    def __init__(self,name,profession,nationality):
        self.name = name
        self.profession = profession
        self.nationality = nationality

    def print_info(self):
        print("\nHere's your character registered Data: ")
        print(self.name)
        print(self.profession)
        print(self.nationality)


    def known_by(self):
        print("\nAccording to our database, your character is known to be:")
        if (self.name == "Antoine"):
            print("A drunk hopeless man!")

        elif (self.name == "Johann"):
            print("A very handsome guy!")

        else:
            print("Untrackable!")

char_name = input("Type your character Name: ") #if input is "Antoine" or "Johann", it prints you a personalized "known by" statement.
char_prof = input("Type your character Profession: ")
char_nation = input("Type your character Nationality: ")

c1 = Character (char_name,char_prof,char_nation)

c1.print_info()
c1.known_by()

