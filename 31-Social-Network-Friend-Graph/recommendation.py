def recommend_friends(graph, user):

    friends = graph.get_friends(user)
    suggestions = {}

    for friend in friends:
        for foaf in graph.get_friends(friend):  # friend of a friend
            if foaf != user and foaf not in friends:
                suggestions[foaf] = suggestions.get(foaf, 0) + 1

    sorted_suggestions = sorted(
        suggestions.items(), key=lambda x: x[1], reverse=True
    )

    return sorted_suggestions