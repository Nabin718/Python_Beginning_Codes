class Dog():
    def __init__(self,food, shelter, owner):
        self.food = food
        self.shelter = shelter
        self.owner = owner

    def show_characteristics(self):
        print("The owner of the dog is ",self.owner.title(),".")
        print("The dog lives in ",self.shelter,".")
        print("The dog eat ",self.food,".")

point = Dog('Meat', 'Den', 'Saugat Agasti')
point.show_characteristics()
