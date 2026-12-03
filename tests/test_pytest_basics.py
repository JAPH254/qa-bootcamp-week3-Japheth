def weather_description(temp):
    if temp > 20:
        return "hot"
    else:
        return "cold"

def test_weather_hot():
    assert weather_description(25) == "hot"
    assert weather_description(21) == "hot"

    # unit test
def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def test_add():
    assert add(2, 3) == 5

def test_divide():
    assert divide(10, 2) == 5
    try:
        divide(10, 0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    # fixture
def Usermanager():
    users = []

    def add_user(user):
        users.append(user)

    def get_users():
        return users
    def get_duplicate_usernames():
        usernames = [user["username"] for user in users]
        duplicates = set([username for username in usernames if usernames.count(username) > 1])
        return list(duplicates)

    return add_user, get_users, get_duplicate_usernames

def test_user_manager():
    add_user, get_users, get_duplicate_usernames = Usermanager()

    user1 = {"id": 1, "username": "john"}
    user2 = {"id": 2, "username": "Isaac"}
    user3 = {"id": 3, "username": "john"}  # Duplicate username

    add_user(user1)
    add_user(user2)
    add_user(user3)

    assert get_users() == [user1, user2, user3]
    assert get_duplicate_usernames() == ["john"]
