 #Create class AgeVerification: (4 Marks)
#• Method set_age(age):
#fi If age < 0 : raise ValueError
#fi If age < 18 : raise custom UnderAgeError
#fi If age > 100 : raise custom InvalidAgeError
#fi Else : print 'Valid age!'
#• Handle all exceptions with finally block.


class UnderAgeError(Exception):
    pass

class InvalidAgeError(Exception):
    pass


class AgeVerification:

    def set_age(self, age):

        try:
            if age < 0:
                raise ValueError

            else:
                if age < 18:
                    raise UnderAgeError

                else:
                    if age > 100:
                        raise InvalidAgeError

                    else:
                        print("Valid age!")

        except ValueError:
            print("Age cannot be negative")

        except UnderAgeError:
            print("Under Age")

        except InvalidAgeError:
            print("Invalid Age")

        finally:
            print("Program Ended")


obj = AgeVerification()

obj.set_age(-5)
obj.set_age(15)
obj.set_age(120)
obj.set_age(25)