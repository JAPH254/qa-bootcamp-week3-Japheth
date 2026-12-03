
# User profiles represented as dictionaries

user1 = {
    "id": 1,
    "username": "john",
    "settings": {
        "notifications": True
    }
}

user2 = {
    "id": 2,
    "username": "Isaac"
}

user3 = {
    "id": 3,
    "username": "Elizabeth",
    "settings": {}
}
user4 = {
    "id": 4,
    "username": "Mary",
    "settings": {
        "notifications": False
    }
}




def is_notified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)


print(f"{user1['username']}: {is_notified(user1)}")
print(f"{user2['username']}: {is_notified(user2)}")
print(f"{user3['username']}: {is_notified(user3)}")
print(f"{user4['username']}: {is_notified(user4)}")
