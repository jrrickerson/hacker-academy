backpack = []
current_room = "room_tree"
def room_tree():
    global current_room
    description = " You just fell from the sky with an enourmous clap of thunder, and you landed on the top of a large tree with small, lavender leaves and rough gray bark. The sky is baby blue and the sun is peeking out from behind hot pink clouds. You see something sparkling in the tree beside you."
    options = "next tree or climb down?"
    print(description)
    choice = input(options)
    if choice == "next tree":
        print("You jump to the next tree, there is a shiny thing.")
        current_room = "room_tree2"
    elif choice == "climb down":
        print("You climb down the rough trunk of your tree using protruding branches.")
        current_room = "room_forest_floor"
def room_tree2():
    global current_room
    description = "You are now on the next tree, there is a shiny thing on the leaves in front of you."
    options = "pick up or leave?"
    print(description)
    choice = input(options)
    if choice == "pick up":
        print("You pick up a silver ring with sparkling designs on it and put it in your backpack. You go back to your original tree.")
        backpack.append("ring")
        current_room = "room_tree"
    elif choice == "leave":
        print("You leave the shiny thing where it is and return to your original tree.")
        current_room = "room_tree"
def room_forest_floor():
    global current_room
    description = "Once you reach the forest floor, you notice there is a trail a few feet away from you. The ground is a light mint green, it might be covered in something."
    options = "investigate ground or trail?"
    print(description)
    choice = input (options)
    if choice == "investigate ground":
        print("You pick up some of the ground between your fingers. The soil is brown, just like normal, there is a covering of some sort of mint green lichen or moss over the ground. You walk to the trail.")
        current_room = "room_trail"
    elif choice == "trail":
        print("You walk over to the trail")
        current_room = "room_trail"
def room_trail():
    global current_room
    description = "You are now standing on a trail with a wooden sign in front of you. The sign points in the three directions the trail goes in. However, the letters are too faded to read. There is a sword in a sheath with a scroll on top lying next to the sign."
    options = "left, right, forward, or sword?"
    print(description)
    choice = input(options)
    if choice == "sword":
        print("""You pick up the scroll first, it reads:

Take this sword with you on your journey, you may need it at some point along the way.

You pick up the sword and put it in your backpack.""")
        backpack.append("sword")
        choice = input(options)
        if choice == "right":
            print("You turn down the trail and head to the right.")
            current_room = "room_right"
        elif choice == "left":
            print("You turn down the trail and head to the left.")
            current_room = "room_left"
        elif choice == "forward":
            print("You continue forward along the trail.")
            current_room = "room_forward"
    elif choice == "right":
        print("You turn down the trail and head to the right.")
        current_room = "room_right"
    elif choice == "left":
        print("You turn down the trail and head to the left")
        current_room = "room_left"
    elif choice == "forward":
        print("You continue forward along the trail.")
        current_room = "room_forward"
def room_right():
    global current_room
    description = "You are walking along the trail when you suddenly trip over something! You turn to look at what it is and you see a blue-gray pitbull/lab mix dog with ice blue eyes staring back at you. You get up onto your feet and call it over to you to look at the tag on its collar, the name on the tag is Bob."
    options = "continue or go back?"
    print(description)
    choice = input(options)
    if choice == "continue":
        print("You continue along the trail, Bob follows you.")
        current_room = "room_cliff"
    elif choice == "go back":
        print("You turn and go back to the crossroads from before, Bob follows you.")
        current_room = "room_trail"
def room_cliff():
    global current_room
    description = "You walk out of the woods onto a cliff. There is no way to go any farther, you turn and go back to the crossroads from before."
    print(description)
    current_room = "room_trail"
def room_forward():
    global current_room
    description = "You walk forward along the trail."
    print(description)
    current_room = "room_villiage"
def room_villiage():
    global current_room
    description = "As you are walking along the trail, you see the trees start to thin ahead of you. You step into a large clearing filled by a villiage. There doesn't seem to be anyone around, and as you get farther into the villiage, you notice most of the buildings are crumbling. Everything is covered in a layer of dust, and there are cobwebs scattered about. There are wooden boxes and crates around you."
    options = "Do you want to try opening some of them?"
    print(description)
    choice = input(options)
    if choice == "yes":
        print("You open up some of the crates and boxes. Most of them are either empty or uninteresting, but a few of them contain pieces of treasure. there is one box with a swirling pearlescent liquid encased in a small, glass bottle. You put the bottle and a handful of jewels and coins into your backpack.")
        backpack.append("treasure")
        backpack.append("potion")
        print("You head back down the trail to the crossroads from earlier after a little more exploring.")
        current_room = "room_trail"
    elif choice == "no":
        print("You explore the abandoned villiage a little more before heading back down the trail to the earlier crossroads.")
        current_room = "room_trail"
def room_left():
    global current_room
    description = "You walk for a while along the trail, it is starting to get dark. Just as you begin to worry about finding a place to stay for the night, you walk out of the forest. The path you are on keeps going, winding up a large hill to a lavender castle made of sparkling crystal the same color as the tree leaves in the forest."
    print(description)
    current_room = "room_castle"
def room_castle():
    global current_room
    description = "You walk up the path towards the castle. As you get closer, you start to see figures moving about. They are knights in shining, purple armor, training battle skills in the field in front of the castle. When they see you, they are defensive and their 30 foot tall army leader comes around the side of the castle. He is also clad in purple armor."
    options = "They want to take you to the dungeon, do you want to fight, argue, or go willingly?"
    print(description)
    choice = input(options)
    if choice == "go willingly":
        print("The knights take you to the dungeon")
        current_room = "room_dungeon"
    elif choice == "fight":
        print("You try to fight them off, but you are no match for the army leader. He takes you as a prisoner, and the knights escort you to the dungeon.")
        cuurrent_room = "room_dungeon"
    elif choice == "argue":
        print("You try to argue that you are not a threat, but no one will listen.")
        choice2 = input("Do you want to fight or go willingly?")
        if choice == "fight":
            print("You try to fight them off, but you are no match for the army leader. He takes you as a prisoner, and the knights escort you to the dungeon.")
            current_room ="room_dungeon"
        elif choice2 == "go willingly":
            print("The knights take you to the dungeon.")
            current_room = "room_dungeon"
def room_dungeon():
    global current_room
    description = "The dungeon is dark and gloomy, and there are cells with iron bars lining the walls. The knights put you in one of the cells and leave a guard to keep watch over you. Your backpack gets put at the other end of the room. A little while later, someone comes into the dungeon and gives you a plate of food. You eat the food and hydrate, then your eyes drift closed. When you wake, there is a different guard in front of you than before. A few knights come into the dungeon and take you out of your cell."
    print(description)
    current_room = "room_throne_room"
def room_throne_room():
    global current_room
    description = "The knights lead you through the palace halls until you reach two enourmous gold doors. When they open, you walk through the doorway into a large throne room. There is someone seated on a throne that matches the doors who you assume to be the king. He asks you who you are and where you came from, and you tell hime everything that has happened along your journey through this realm. he apologized sincerely for the misunderstanding of putting you in the dungeon, gives you back your backpack, and explains that he has been searching for an adventurer like you. You become become friends with the nice king, army general, and knights. The king tells you his best scout has not yet returned from a mission to find a very important item, a long lost family heirloom. He wants you to find him and help him with his quest, and in return, the nice king will help you get back home. He explains what the family heirloom looks like."
    print(description)
    current_room = "room_bedroom"
def room_bedroom():
    global current_room
    description = "The next morning, you receive a letter from the king asking you to meet him at the stables so he can give you a horse and gifts for your travels."
    print(description)
    current_room = "room_stables"
def room_stables():
    global current_room
    description = "After breakfast, you meet the king and the army leader at the stables. One of the knights is holding the reins of a horse that is all saddled up and ready for you. The king steps forward and hands you your backpack, which now has food, a first aid kit, and tools to make a fire. He then hangs a compass around your neck and tells you it will help guide you on your quest."
    description2 = "The army leader steps forward and hands you a shield to go along with your sword. You climb onto your horse, say goodbye to your friends, and set off along an unfamiliar road."
    description3 = "The army leadr steps forward and hands you a sword and shield. You climb onto your horse, say goodbye to your friends, and set off along an unfamiliar road."
    options = "Do you have a sword from earlier along your journey?"
    backpack.append("food")
    backpack.append("first aid kit")
    backpack.append("firestarters")
    backpack.append("compass")
    print(description)
    choice = input(options)
    if choice == "yes":
        print(description2)
        backpack.append("shield")
        current_room = "room_crossroad"
    elif choice == "no":
        print(description3)
        backpack.append("shield")
        backpack.append("sword")
        current_room = "room_crossroad"
def room_crossroad():
    global current_room
    description = "You travel along the dirt road for a little while until you reach a crossroad."
    options = "Do you want to go left, forward, or right?"
    print(description)
    choice = input(options)
    if choice == "left":
        print("Your compass tells you the way you chose is West, you turn and head down the path.")
        current_room = "room_left2"
    elif choice == "right":
        print("Your compass tells you the way you chose is East, you turn and head down the path.")
        current_room = "room_right2"
    elif choice == "forward":
        print("Your compass tells you the way you chose is North, you continue on down the path.")
        current_room = "room_forward2"
def room_left2():
    global current_room
    description = "You are riding along the path, and you raelize that someone else on horseback is coming towards you. You realize he is wearing the royal crest. You talk to him and find out that he is the scout you have been sent to help, and that he has been all the way up the west road and has found nothing of the king's family heirloom. The road he has come from is very long, and you must turn back and explore another path."
    print(description)
    current_room = "room_crossroad"
def room_forward2():
    global current_room
    description = "You reach a fork in the road after a little while, on road leads into the forest, the other goes toward the mountains."
    options = "mountains or forest?"
    print(description)
    choice = input(options)
    if choice == "forest":
        print("You turn down the forest path. A little ways along, you find a cottage. No one responds when you knock, the lights are off, and the door is locked. You go back and go down the montain road.")
        current_room = "room_mountain_path"
    elif choice == "mountains":
        print("You head down the mountain road.")
        current_room = "room_mountain_path"
def room_mountain_path():
    global current_room
    description = "The path becomes quite rocky, and dead ends at the mouth of a cave. You decide it's worth checking out, tie your horse up, and step inside."
    print(description)
    current_room = "room_cave"
def room_cave():
    global current_room
    description = "You walk through the cave, and in the very last chamber, you see a mouintain of treasure. Over in the corner, you see a large nest with eggs in it. You turn and find that a dragon has snuck up on you and is now looming over you. She accuses you of stealing one of her eggs, and you tell her you did not, but you would be willing to help her find out who did. She tells you she found some footprints going toward the east, but was unable to follow. She says she will reward you if you bring the stolen egg back safely. You agree to find it, get your horse, and go back to the crossroad."
    print(description)
    current_room = "room_crossroad"
def room_right2():
    global current_room
    description = "Along the road, you reach a large city."
    description2 = "Along the road, you reach a large city. While you are riding, you realize you have turned down a dark alleyway, and there are no other people around. You hear voices around the corner, dismount your horse, and peek around the corner. There are thieves there."
    options = "Did you meet a dragon yet?"
    options2 = "Do you want to listen to what they are saying, or sneak away?"
    print(description)
    choice = input(options)
    if choice == "no":
        print("Go back and try the forward road.")
        current_room = "room_crossroad"
    elif choice == "yes":
        print(description2)
        choice2 = input(options2)
        if choice2 == "sneak away":
            print("You try to sneak back to your horse, but the thieves have noticed you! They take you and your horse captive.")
            current_room = "room_thieves_den"
        elif choice2 == "listen":
            print("You press your back against the alley wall and strain your ears to hear what the thieves are saying. You find out that they are the ones who stole the dragon egg, and are planning to sell or trade it. They are hiding it at a cottage in the woods, to the north of the crossroad. You must go there so you can get the egg back to the dragon.")
            current_room = "room_cottage"
def room_thieves_den():
    global current_room
    print("You have been captured. This is the end of this path.")
    choice = input("Do you want to return to your last choice?")
    if choice == "yes":
        print("Okay")
        current_room = "room_right2"
    elif choice == "no":
        print("GAME OVER")
        choice = input("Would you like to play again?")
        if choice == "yes":
            print("Okay")
            current_room = "room_tree"
        elif choice == "no":
            print("Okay")
def room_cottage():
    global current_room
    description = "You come up to the cottage and tie your horse to the fence."
    options = "Do you want to attack head-on, or sneak-attack"
    print(description)
    choice = input(options)
    if choice == "attack head-on":
        print("You burst through the door, fight the thieves, grab the dragon egg, get back to your horse, and ride to the cave.")
        current_room = "room_cave2"
    elif choice == "sneak-attack":
        print("You sneak in, take down the thieves, grab the dragon egg, get back to your horse, and ride back to the cave.")
        current_room = "room_cave2"
def room_cave2():
    global current_room
    description = "The dragon is very grateful, and in return for returning her egg, she lets you look through her treasure and take a piece with you. To your surprise, you find the king's long lost family heirloom. It's an an ornately carved box that fits perfectly in both of your hands. It has a pendant and polished stone in it, both are dark blue with swirling lavender and pearl colors. You take the box and its contents with you, say goodbye to the dragon, and leave the cave."
    options = "Have you found the scout yet?"
    print(description)
    choice = input(options)
    if choice == "yes":
        print("You and the scout go back to the castle to meet with the king.")
        current_room = "room_throne_room2"
    elif choice == "no":
        print("You turn down the left road at the earlier crossroad. The scout is riding towards you, the two of you go back to the castle to meet with the king.")
        current_room = "room_throne_room2"
def room_throne_room2():
    global current_room
    description = """When you get back to the throne room at the castle, you hand the box to the king. He thanks you and tells you the stone and pendant are called traveling stones, which can teleport you anywhere inside and outside of the realm. He then hands you the pendant and says it will get you back home, and allow you to visit. You bid farewell to your new friends, and return home.

END OF STORY"""
while True:
    if current_room == "room_tree":
        room_tree()
    elif current_room == "room_tree2":
        room_tree2()
    elif current_room == "room_forest_floor":
        room_forest_floor()
    elif current_room == "room_trail":
        room_trail()
    elif current_room == "room_right":
        room_right()
    elif current_room == "room_cliff":
        room_cliff()
    elif current_room == "room_forward":
        room_forward()
    elif current_room == "room_villiage":
        room_villiage()
    elif current_room == "room_left":
        room_left()
    elif current_room == "room_castle":
        room_castle()
    elif current_room == "room_dungeon":
        room_dungeon()
    elif current_room == "room_throne_room":
        room_throne_room()
    elif current_room == "room_bedroom":
        room_bedroom()
    elif current_room == "room_stables":
        room_stables()
    elif current_room == "room_crossroad":
        room_crossroad()
    elif current_room == "room_left2":
        room_left2()
    elif current_room == "room_forward2":
        room_forward2()
    elif current_room == "room_mountain_path":
        room_mountain_path()
    elif current_room == "room_cave":
        room_cave()
    elif current_room == "room_right2":
        room_right2()
    elif current_room == "room_thieves_den":
        room_thieves_den()
    elif current_room == "room_cottage":
        room_cottage()
    elif current_room == "room_cave2":
        room_cave2()
    elif current_room == "room_throne_room2":
        room_throne_room2()

