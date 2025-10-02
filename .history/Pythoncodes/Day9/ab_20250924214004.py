# Approch 1
import A
import b

object_1 = A.Animal()
object_2 = b.Animal_Age()

object_1.dog()
object_2.dog_age()


# Approch 2
from A import Animal
from b import Animal_Age

obj1=Animal()
obj1.animalname()


obj2=Animal_Age()
obj2.dog_age()


