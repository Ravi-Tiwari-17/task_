 #Create a Hybrid Inheritance program: (3 Marks)
#• Father: property(), business()
#• Son(Father): study()
#• Daughter(Father): dance()
#GrandChild(Son, Daughter): gaming()
#Create object of GrandChild and call ALL methods


#parent clASS
# Parent Class
class Father:

    def property(self):
        print("Father has property")

    def business(self):
        print("Father runs a business")


# Child Class1
class Son(Father):

    def study(self):
        print("Son is studying")


# Child Class2
class Daughter(Father):
    def dance(self):
        print("Daughter likes dancing")


# GrandChild Class
class GrandChild(Son, Daughter):
   def gaming(self):
        print("GrandChild likes gaming")


#object
g = GrandChild()

g.property()
g.business()
g.study()
g.dance()
g.gaming()