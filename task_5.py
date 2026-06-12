 #Create a Login System: (4 Marks)
# Private variable __password = 'python@123'
#• Private variable __attempts = 3
#• Method login(password):
#fi Wrong password: attempts -= 1, show remaining
#fi If attempts == 0: raise AccountLockedError
#fi Correct: print 'Login successful!'
#• Handle AccountLockedError with finally block.




class AccountLockedError(Exception):
    pass


class LoginSystem:

    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):

        if password == self.__password:
            print("Login successful!")

        else:
            self.__attempts = self.__attempts - 1
            print("Wrong password")
            print("Remaining attempts =", self.__attempts)

            if self.__attempts == 0:
                raise AccountLockedError("Account Locked")


obj = LoginSystem()

try:
    obj.login("abc")
    obj.login("123")
    obj.login("xyz")

except AccountLockedError as e:
    print(e)

finally:
    print("Login process completed")