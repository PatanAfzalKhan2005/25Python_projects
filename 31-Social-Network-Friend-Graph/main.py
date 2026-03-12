from graph import SocialGraph
from recommendation import recommend_friends

network = SocialGraph()

while True:

    print("\n--- Social Network Menu ---")
    print("1. Add User")
    print("2. Add Friendship")
    print("3. Show Friends")
    print("4. Mutual Friends")
    print("5. Recommend Friends")
    print("6. Show Network")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        user = input("Enter username: ")
        network.add_user(user)

    elif choice == "2":
        u1 = input("User1: ")
        u2 = input("User2: ")
        network.add_friend(u1, u2)

    elif choice == "3":
        user = input("Username: ")
        print("Friends:", network.get_friends(user))

    elif choice == "4":
        u1 = input("User1: ")
        u2 = input("User2: ")
        print("Mutual:", network.mutual_friends(u1, u2))

    elif choice == "5":
        user = input("Username: ")
        rec = recommend_friends(network, user)

        print("Friend Suggestions:")
        for r in rec:
            print(r[0], "score:", r[1])

    elif choice == "6":
        network.show_network()

    elif choice == "7":
        break