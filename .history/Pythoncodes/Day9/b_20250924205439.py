class Age:
    def dog_age(self):
        self.age = int(input("Enter the dog age: "))
        print(f'Dog age is: {self.age}')

obj_q = Age()
obj_q.dog_age()