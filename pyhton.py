import time

# Define the rooms and their corresponding riddles
rooms = {
    "Room 1": {
        "riddle": "I speak without a mouth and hear without ears. I have no body, but I come alive with the wind. What am I?",
        "answer": "echo",
        "hint": "It's a sound phenomenon.",
        "monster": False
    },
    "Room 2": {
        "riddle": "I have keys but open no locks. I have space but no room. You can enter, but you can't go outside. What am I?",
        "answer": "keyboard",
        "hint": "You use me to type on a computer.",
        "monster": False
    },
    "Room 3": {
        "riddle": "The more you take, the more you leave behind. What am I?",
        "answer": "footsteps",
        "hint": "You make these when you walk.",
        "monster": False
    },
    "Room 4": {
        "riddle": "What has to be broken before you can use it?",
        "answer": "egg",
        "hint": "It's something you often eat for breakfast.",
        "monster": False
    },
    "Room 5": {
        "riddle": "What is so fragile that saying its name breaks it?",
        "answer": "silence",
        "hint": "It's the absence of sound.",
        "monster": True  # This is the monster room
    },
    "Room 6": {
        "riddle": "I’m tall when I’m young, and I’m short when I’m old. What am I?",
        "answer": "candle",
        "hint": "It provides light when lit.",
        "monster": False
    },
    "Room 7": {
        "riddle": "What begins with T, ends with T, and has T in it?",
        "answer": "teapot",
        "hint": "You pour this to serve tea.",
        "monster": False
    },
    "Room 8": {
        "riddle": "What can travel around the world while staying in a corner?",
        "answer": "stamp",
        "hint": "You find this on letters.",
        "monster": False
    },
    "Room 9": {
        "riddle": "What has a head and a tail but no body?",
        "answer": "coin",
        "hint": "You use this to buy things.",
        "monster": False
    },
    "Room 10": {
        "riddle": "I can be cracked, made, told, and played. What am I?",
        "answer": "joke",
        "hint": "It's often used to make people laugh.",
        "monster": False
    }
}

def play_game():
    print("Welcome to the Adventurous Riddle Game!")
    print("You must solve the riddles in each room to find the treasure.")
    print("Type 'exit' at any time to quit the game.")
    print("You can move to the next room by typing 'next', or choose a specific room.")
    time.sleep(1)

    score = 0
    current_room = "Room 1"
    completed_rooms = set()

    while True:
        if current_room in completed_rooms:
            print("You've already completed this room. Please choose another room.")
            current_room = input("Enter a new room (e.g., 'Room 2') or type 'next' to go to the next room: ").strip()
            continue

        print(f"\nEntering {current_room}...")
        time.sleep(1)

        # Check if the current room has a monster
        if rooms[current_room]["monster"]:
            print("Oh no! A monster has defeated you!")
            print("Game Over.")
            break

        attempts = 0
        while True:
            print(rooms[current_room]["riddle"])
            answer = input("Your answer (or type 'exit' to quit): ").strip().lower()

            if answer == 'exit':
                print("Thank you for playing! Your final score is:", score)
                return

            attempts += 1

            if answer == rooms[current_room]["answer"]:
                print("Correct! You may proceed to the next room.")
                score += max(0, 10 - attempts)
                completed_rooms.add(current_room)
                break
            else:
                print("Incorrect. Try again!")
                if attempts == 3:
                    print("Hint:", rooms[current_room]["hint"])
                elif attempts > 3:
                    print("Don't give up! Keep trying.")

        # Check for victory condition
        if len(completed_rooms) == len(rooms) - 1:  # All except monster room
            print("\nCongratulations! You've solved all the riddles and found the treasure!")
            print("Your final score is:", score)
            break

        # Move to next room or choose a new one
        next_room = input("Do you want to move to the next room (type 'next') or choose a room (e.g., 'Room 2')? ").strip()

        if next_room.lower() == 'next':
            room_names = list(rooms.keys())
            current_index = room_names.index(current_room)
            for i in range(1, len(room_names)):
                potential_room = room_names[(current_index + i) % len(room_names)]
                if potential_room not in completed_rooms:
                    current_room = potential_room
                    break
        elif next_room in rooms:
            if next_room in completed_rooms:
                print("You've already completed this room. Please choose another room.")
            else:
                current_room = next_room
        else:
            print("Invalid room choice. Please try again.")

if __name__ == "__main__":
    play_game()
