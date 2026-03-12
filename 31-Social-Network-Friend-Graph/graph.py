from collections import defaultdict

class SocialGraph:
    def __init__(self):
        self.graph = defaultdict(set)

    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()

    def add_friend(self, user1, user2):
        self.graph[user1].add(user2)
        self.graph[user2].add(user1)

    def get_friends(self, user):
        return self.graph[user]

    def mutual_friends(self, user1, user2):
        return self.graph[user1].intersection(self.graph[user2])

    def show_network(self):
        for user, friends in self.graph.items():
            print(user, "->", list(friends))