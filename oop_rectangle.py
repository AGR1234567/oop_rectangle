#class Student:
#    def __init__(self, firstname, lastname, age, section):
#        self.firstname=firstname
#        self.lastname=lastname
#        self.age=age
#        self.section=section
#
#    def print_details(self):
#        print(f'First name : {self.firstname}, Last name : {self.lastname}, Age : {self.age}, Section : {self.section}')
#
#S1=Student('Bob', 'Peters', '16', '11C')
#S1.print_details()

import pgzrun
import pygame
pygame.init()

WIDTH=600
HEIGHT=800

Screen=pygame.display.set_mode((600, 800))

class Rectangle:
    def __init__(self, x, y, w, h, color):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.color=color
        self.dim=(self.x, self.y, self.w, self.h)

    def draw():
        pygame.draw.rect(self.Screen, self.color, self.dim)
    
rect1=Rectangle((100, 100), (200, 300), 'red')

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    Screen.fill('white')
    rect1.draw()
    pygame.display.update()