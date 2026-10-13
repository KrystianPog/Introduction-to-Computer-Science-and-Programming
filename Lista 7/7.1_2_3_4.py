# lista 7 zadanie 1,2,3,4

import random as rn
import matplotlib.pyplot as plt


class Rocket():
    def __init__(self,x=0,y=0,marker=None,color=None,size=None):
        self.x = x
        self.y = y
        self.marker = marker
        self.color = color
        self.size = size

    def move(self,x,y):
        self.x += x
        self.y += y

    def get_position(self):
        return f"x:{self.x} y:{self.y}"

    def get_distance(self,other):
        return ((self.x-other.x)**2 + (self.y-other.y)**2)**(1/2)

    def if_collision(self,other):
        return self.get_distance(other)<9

    def pimp_my_rocket(self):
        r = rn.random()
        g = rn.random()
        b = rn.random()
        self.color = (r,g,b)
        self.marker = rn.choice(["^","o","*","s"])
        self.size = rn.randrange(10,20)


rocket=Rocket()
for i in range(5):
    rocket.move(rn.uniform(-10,10),rn.uniform(-10,10))
    print(rocket.get_position())


def if_collision_exists(fleet):
    collided = False
    for rocket1 in fleet:
        for rocket2 in fleet:
            if rocket1.if_collision(rocket2) and rocket1 != rocket2:
                collided = True
                
    return collided

                
def remove_collisions(fleet):
    for rocket1 in fleet:
        for rocket2 in fleet:
            rocket1.move(rn.uniform(-2, 2), rn.uniform(-2, 2))



#flota 5 rakiet
def flota():
    fleet = []
    print("\nflota:")
    for _ in range(5):
        rocket=Rocket()
        rocket.pimp_my_rocket()
        fleet.append(rocket)
    for i in range (5):
        for rocket1 in fleet:
            plt.subplot(2,3,i+1)
            plt.title(f"Wykres {i+1}")
            rocket1.move(rn.uniform(-5,5),rn.uniform(-5,5))
            plt.plot(rocket1.x,rocket1.y,marker=rocket1.marker,color=rocket1.color,ms=rocket1.size)
            
        while if_collision_exists(fleet):
            remove_collisions(fleet)
            
        for rocket1 in fleet:
            print(f"rakieta {fleet.index(rocket1)+1} {rocket1.get_position()}")
            for rocket2 in fleet:
                if (rocket1 != rocket2):
                    print(f"odległośc od rakiety {fleet.index(rocket2)+1}: {rocket1.get_distance(rocket2)}")
        print("\n")
        plt.xticks((-25,25))
        plt.yticks((-25,25))
    plt.show()


flota()
