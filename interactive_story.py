import random

print("Hi! This is a small interactive story.\n")

play_again = "yes"
# Main loop to allow replays
while play_again != "no":
    
    if play_again == "yes":
        story_choice = input("Please enter a number of story (1, 2, 3 or mysterious other option):\n")
        if story_choice in ["1", "2", "3"]:
            selected_story = story_choice
        else:
            selected_story = str(random.randint(1, 3))
            print("Your input was not 1, 2, or 3. The story is chosen randomly!\n")
        
        print("Now please enter following words:\n")

        adj1 = input("Adjective: ")
        adj2 = input("Other adjective: ")
        adj3 = input("And another adjective: ")
        adj4 = input("Fourth adjective: ")
        adj5 = input("Last adjective: ")
        fel1 = input("Another one, but about feeling: ")
        fel2 = input("And second feeling too: ")
        advl = input("Adverb ending in -ly: ")
        anml = input("Animal: ")
        colr = input("Colour: ")
        mgc1 = input("Magical creatures (plural): ")
        mgc2 = input("Other magical creatures (plural): ")
        mtim = input("Measure of time: ")
        tran = input("Mode of transportation: ")
        non1 = input("Noun: ")
        non2 = input("Another noun: ")
        non3 = input("Noun. Yet another: ")
        non4 = input("And other noun: ")
        non5 = input("Last singular noun: ")
        pnn1 = input("Plural noun: ")
        pnn2 = input("Second and last one plural noun: ")
        nmb1 = input("Number: ")
        nmb2 = input("Another number: ")
        bdy1 = input("Part of the body: ")
        bdy2 = input("Other part of the body: ")
        plce = input("Place: ")
        pnme = input("Someone's name: ")
        room = input("Room in a house: ")
        slly = input("Silly word: ")
        vrb1 = input("Verb: ")
        vrb2 = input("Another verb: ")
        vrbg = input("And verb ending in -ing: ")
    
    elif play_again == "story":
        story_choice = input("Please enter a number of story (1, 2, 3 or mysterious other option):\n")
        if story_choice in ["1", "2", "3"]:
            selected_story = story_choice
        else:
            selected_story = str(random.randint(1, 3))
            print("Your input was not 1, 2, or 3. The story is chosen randomly!\n")

    if selected_story == "1":
        print(f"It was about {nmb1} {mtim} ago when I arrived at the hospital in a {tran}. The hospital is a {adj1} place, there are a lot of {adj2} {non1} here. There are nurses here who have {colr} {bdy1}. If someone wants to come into my room I told them that they have to {vrb1} first. I've decorated my room with {nmb2} {non2}. Today I talked to a doctor and they were wearing a {non3} on their {bdy2}. I heard that all doctors {vrb2} {non4} every day for breakfast. The most {adj3} thing about being in the hospital is the {slly} {non5}!")
        
    elif selected_story == "2":
        print(f"This weekend I am going camping with {pnme}. I packed my lantern, sleeping bag, and {non1}. I am so {fel1} to {vrb1} in a tent. I am {fel2} we might see a(n) {anml}, I hear they're kind of dangerous. While we're camping, we are going to hike, fish, and {vrb2}. I have heard that the {colr} lake is great for {vrbg}. Then we will {advl} hike through the forest for {nmb1} {mtim}. If I see a {adj2} {anml} while hiking, I am going to bring it home as a pet! At night we will tell {nmb2} {slly} stories and roast {non2} around the campfire!!")
        
    elif selected_story == "3":
        print(f"Dear {pnme}, I am writing to you from a {adj1} castle in an enchanted forest. I found myself here one day after going for a ride on a {colr} {anml} in {plce}. There are {adj2} {mgc1} and {adj3} {mgc2} here! In the {room} there is a pool full of {non1}. I fall asleep each night on a {non2} of {pnn1} and dream of {adj4} {pnn2}. It feels as though I have lived here for {nmb1} {mtim}. I hope one day you can visit, although the only way to get here now is {vrbg} on a {adj5} {non5}!!")

    print("What would you like to do?")
    print("1 - Try another story with the same words")
    print("2 - Enter new words and see a story")
    print("3 - Exit")
    
    choice = input("\nEnter 1, 2, or 3: ")
    
    if choice == "1":
        play_again = "story"
    elif choice == "2":
        play_again = "yes"
    else:
        play_again = "no"

print("Thank you for playing! Goodbye!")