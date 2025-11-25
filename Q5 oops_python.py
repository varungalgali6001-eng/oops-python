class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password    # private password

    def login(self, entered_pass):
        if entered_pass == self.__password:
            print("Login successful")
        else:
            print("Wrong password")

u = User("Varun", "1234")
u.login("1234")
