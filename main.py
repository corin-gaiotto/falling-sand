import pygame as pg
import numpy as np
import random

size = 128

screen = pg.display.set_mode((size,size+20))
clock = pg.time.Clock()

class ObjectType:
    def __init__(self):
        self.color = [(255,255,255)]
    def Decide(self, posx, posy, arr, newArr):
        pass

class Sand(ObjectType):
    def __init__(self):
        self.color = [(194,178,68)]
    def Decide(self, posx, posy, arr, newArr):
        if posy+1 < arr.shape[1]:
            if arr[posx,posy+1] == 0 and newArr[posx,posy+1] == 0:
                newArr[posx,posy+1] = 1
                newArr[posx,posy] = 0
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy+1] == 0 and newArr[posx+1,posy+1] == 0:
                newArr[posx+1,posy+1] = 1
                newArr[posx,posy] = 0
                return 0
            elif posx > 0 and arr[posx-1,posy+1] == 0 and newArr[posx-1,posy+1] == 0:
                newArr[posx-1,posy+1] = 1
                newArr[posx,posy] = 0
                return 0

        # Staying still check
        if arr[posx,posy] == 1 and newArr[posx,posy] == 1:
            newArr[posx,posy] = 1

class Gunpowder(ObjectType):
    def __init__(self):
        self.color = [(12,12,12)]
    def Decide(self, posx, posy, arr, newArr):
        if posy+1 < arr.shape[1]:
            if arr[posx,posy+1] == 0 and newArr[posx,posy+1] == 0:
                newArr[posx,posy+1] = 7
                newArr[posx,posy] = 0
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy+1] == 0 and newArr[posx+1,posy+1] == 0:
                newArr[posx+1,posy+1] = 7
                newArr[posx,posy] = 0
                return 0
            elif posx > 0 and arr[posx-1,posy+1] == 0 and newArr[posx-1,posy+1] == 0:
                newArr[posx-1,posy+1] = 7
                newArr[posx,posy] = 0
                return 0

        # Staying still check
        if arr[posx,posy] == 1 and newArr[posx,posy] == 1:
            newArr[posx,posy] = 7

class Smoke(ObjectType):
    def __init__(self):
        self.color = [(100,100,100)]
        self.rightFlowSpeed = 3
        self.flowThrough = [0,1,2,7]
    def Decide(self, posx, posy, arr, newArr):

        if posy-1 > 0:
            for i in self.flowThrough:
                if arr[posx,posy-1] == i:
                    newArr[posx,posy-1] = 4
                    newArr[posx,posy] = i
                    return 0
                
        
        if posy-1 > 0:
            if arr[posx,posy-1] in self.flowThrough and newArr[posx,posy-1] in self.flowThrough:
                newArr[posx,posy-1] = 4
                newArr[posx,posy] = arr[posx,posy-1]
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy-1] in self.flowThrough and newArr[posx+1,posy-1] in self.flowThrough:
                newArr[posx+1,posy-1] = 4
                newArr[posx,posy] = arr[posx+1,posy-1]
                return 0
            elif posx > 0 and arr[posx-1,posy-1] in self.flowThrough and newArr[posx-1,posy-1] in self.flowThrough:
                newArr[posx-1,posy-1] = 4
                newArr[posx,posy] = arr[posx-1,posy-1]
                return 0

        if random.randint(0,1) == 0:
            k = 0
            for i in range(1,self.rightFlowSpeed):
                if posx+i < arr.shape[0] and arr[posx+i,posy] in self.flowThrough and newArr[posx+i,posy] in self.flowThrough:
                    k+=1
                else:
                    break
            if k != 0:
                newArr[posx+k,posy] = 4
                newArr[posx,posy] = arr[posx+k,posy]
                return 0
        k = 0
        for i in range(1,self.rightFlowSpeed):
            if posx > 0 and arr[posx-i,posy] in self.flowThrough and newArr[posx-i,posy] in self.flowThrough:
                k+=1
            else:
                break
        if k != 0:
            newArr[posx-k,posy] = 4
            newArr[posx,posy] = arr[posx-k,posy]
            return 0
                
        # Staying still check
        if arr[posx,posy] == 4 and newArr[posx,posy] == 4:
            newArr[posx,posy] = 4

class Steam(ObjectType):
    def __init__(self):
        self.color = [(100,100,255)]
        self.rightFlowSpeed = 3
        self.revertChance = 0.002
        self.flowThrough = [0,1,2,4,7]
    def Decide(self, posx, posy, arr, newArr):
        if random.random() < self.revertChance:
            newArr[posx,posy] = 2
            return 0
        # Sand, Water
        if posy-1 > 0:
            for i in self.flowThrough:
                if arr[posx,posy-1] == i:
                    newArr[posx,posy-1] = 6
                    newArr[posx,posy] = i
                    return 0
                
        
        if posy-1 > 0:
            if arr[posx,posy-1] in self.flowThrough and newArr[posx,posy-1] in self.flowThrough:
                newArr[posx,posy-1] = 6
                newArr[posx,posy] = arr[posx,posy-1]
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy-1] in self.flowThrough and newArr[posx+1,posy-1] in self.flowThrough:
                newArr[posx+1,posy-1] = 6
                newArr[posx,posy] = arr[posx+1,posy-1]
                return 0
            elif posx > 0 and arr[posx-1,posy-1] in self.flowThrough and newArr[posx-1,posy-1] in self.flowThrough:
                newArr[posx-1,posy-1] = 6
                newArr[posx,posy] = arr[posx-1,posy-1]
                return 0

        if random.randint(0,1) == 0:
            k = 0
            for i in range(1,self.rightFlowSpeed):
                if posx+i < arr.shape[0] and arr[posx+i,posy] in self.flowThrough and newArr[posx+i,posy] in self.flowThrough:
                    k+=1
                else:
                    break
            if k != 0:
                newArr[posx+k,posy] = 6
                newArr[posx,posy] = arr[posx+k,posy]
                return 0
        k = 0
        for i in range(1,self.rightFlowSpeed):
            if posx > 0 and arr[posx-i,posy] in self.flowThrough and newArr[posx-i,posy] in self.flowThrough:
                k+=1
            else:
                break
        if k != 0:
            newArr[posx-k,posy] = 6
            newArr[posx,posy] = arr[posx-k,posy]
            return 0
                
        # Staying still check
        if arr[posx,posy] == 6 and newArr[posx,posy] == 6:
            newArr[posx,posy] = 6

class Fire(ObjectType):
    def __init__(self):
        self.spreadChances = [0,0,0,0.1,0,0,0,0.5,0,0.5]
        self.color = [(255,100,0)]*5+[(255,0,0),(100,255,0),(150,150,0)]
    def Decide(self, posx, posy, arr, newArr):
        if random.randint(0,49) == 0:
            newArr[posx,posy] = 4
            return 0
        if posy-1>0:
            if random.random() < self.spreadChances[arr[posx,posy-1]]:
                newArr[posx,posy-1]=5
        if posy+1<arr.shape[1]:
            if random.random() < self.spreadChances[arr[posx,posy+1]]:
                newArr[posx,posy+1]=5
        if posx-1>0:
            if random.random() < self.spreadChances[arr[posx-1,posy]]:
                newArr[posx-1,posy]=5
        if posx+1<arr.shape[0]:
            if random.random() < self.spreadChances[arr[posx+1,posy]]:
                newArr[posx+1,posy]=5

class Oil(ObjectType):
    def __init__(self):
        self.color = [(75,0,0)]
        self.rightFlowSpeed = 10
        self.flowThrough = [1,7]
    def Decide(self, posx, posy, arr, newArr):
        # Sand
        if posy-1 > 0:
            for i in self.flowThrough:
                if arr[posx,posy-1] == i and i != 0:
                    newArr[posx,posy-1] = 9
                    newArr[posx,posy] = i


        # Flow
        if posy+1 < arr.shape[1]:
            if arr[posx,posy+1] == 0 and newArr[posx,posy+1] == 0:
                newArr[posx,posy+1] = 9
                newArr[posx,posy] = arr[posx,posy+1]
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy+1] == 0 and newArr[posx+1,posy+1] == 0:
                newArr[posx+1,posy+1] = 9
                newArr[posx,posy] = arr[posx+1,posy+1]
                return 0
            elif posx > 0 and arr[posx-1,posy+1] == 0 and newArr[posx-1,posy+1] == 0:
                newArr[posx-1,posy+1] = 9
                newArr[posx,posy] = arr[posx-1,posy+1]
                return 0
        if random.randint(0,1) == 0:
            k = 0
            for i in range(1,self.rightFlowSpeed):
                if posx+i < arr.shape[0] and arr[posx+i,posy] == 0 and newArr[posx+i,posy] == 0:
                    k+=1
                else:
                    break
            if k != 0:
                newArr[posx+k,posy] = 9
                newArr[posx,posy] = arr[posx+k,posy]
                return 0
        k = 0
        for i in range(1,self.rightFlowSpeed):
            if posx > 0 and arr[posx-i,posy] == 0 and newArr[posx-i,posy] == 0:
                k+=1
            else:
                break
        if k != 0:
            newArr[posx-k,posy] = 9
            newArr[posx,posy] = arr[posx-k,posy]
            return 0

        

        # Staying still check
        if arr[posx,posy] == 9 and newArr[posx,posy] == 9:
            newArr[posx,posy] = 9

class Water(ObjectType):
    def __init__(self):
        self.color = [(0,0,200)]
        self.rightFlowSpeed = 10
        self.flowThrough = [1,7]
    def Decide(self, posx, posy, arr, newArr):
        # Sand
        if posy-1 > 0:
            for i in self.flowThrough:
                if arr[posx,posy-1] == i and i != 0:
                    newArr[posx,posy-1] = 2
                    newArr[posx,posy] = i


        # Flow
        if posy+1 < arr.shape[1]:
            if arr[posx,posy+1] == 0 and newArr[posx,posy+1] == 0:
                newArr[posx,posy+1] = 2
                newArr[posx,posy] = arr[posx,posy+1]
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy+1] == 0 and newArr[posx+1,posy+1] == 0:
                newArr[posx+1,posy+1] = 2
                newArr[posx,posy] = arr[posx+1,posy+1]
                return 0
            elif posx > 0 and arr[posx-1,posy+1] == 0 and newArr[posx-1,posy+1] == 0:
                newArr[posx-1,posy+1] = 2
                newArr[posx,posy] = arr[posx-1,posy+1]
                return 0
        if random.randint(0,1) == 0:
            k = 0
            for i in range(1,self.rightFlowSpeed):
                if posx+i < arr.shape[0] and arr[posx+i,posy] == 0 and newArr[posx+i,posy] == 0:
                    k+=1
                else:
                    break
            if k != 0:
                newArr[posx+k,posy] = 2
                newArr[posx,posy] = arr[posx+k,posy]
                return 0
        k = 0
        for i in range(1,self.rightFlowSpeed):
            if posx > 0 and arr[posx-i,posy] == 0 and newArr[posx-i,posy] == 0:
                k+=1
            else:
                break
        if k != 0:
            newArr[posx-k,posy] = 2
            newArr[posx,posy] = arr[posx-k,posy]
            return 0

            
        # Fire
        if posy+1 < arr.shape[1]:
            if arr[posx,posy+1] == 5 and newArr[posx,posy+1] == 5:
                newArr[posx,posy+1] = 6
                newArr[posx,posy] = 0
                return 0
            elif posx+1 < arr.shape[0] and arr[posx+1,posy+1] == 5 and newArr[posx+1,posy+1] == 5:
                newArr[posx+1,posy+1] = 6
                newArr[posx,posy] = 0
                return 0
            elif posx > 0 and arr[posx-1,posy+1] == 5 and newArr[posx-1,posy+1] == 5:
                newArr[posx-1,posy+1] = 6
                newArr[posx,posy] = 0
                return 0
        if posx+1 < arr.shape[0] and arr[posx+1,posy] == 5 and newArr[posx+1,posy] == 5:
                newArr[posx+1,posy] = 6
                newArr[posx,posy] = 0
                return 0
        elif posx > 0 and arr[posx-1,posy] == 5 and newArr[posx-1,posy] == 5:
            newArr[posx-1,posy] = 6
            newArr[posx,posy] = 0
            return 0


        # Staying still check
        if arr[posx,posy] == 2 and newArr[posx,posy] == 2:
            newArr[posx,posy] = 2

class Wood(ObjectType):
    def __init__(self):
        self.color = [(50,25,0)]
    def Decide(self, posx, posy, arr, newArr):
        pass
class Stone(ObjectType):
    def __init__(self):
        self.color = [(150,150,150)]
    def Decide(self, posx, posy, arr, newArr):
        pass

objectIDs = [ObjectType(), Sand(), Water(), Wood(), Smoke(), Fire(), Steam(), Gunpowder(), Stone(), Oil()]

arr = np.zeros((size,size),dtype=int)

selected = 0


timer = 0
while 1:
    #print(arr)
    screen.fill((128,128,128))
    pg.draw.rect(screen, objectIDs[selected].color[0], pg.Rect(0, size, size, 20))
    mousex, mousey = pg.mouse.get_pos()
    for event in pg.event.get():
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_RIGHT:
                selected = (selected + 1)%10
            elif event.key == pg.K_LEFT:
                selected = (selected - 1)%10
    if pg.mouse.get_pressed()[0]:
        for y in range(-3,4):
            for x in range(-3,4):
                if random.randint(0,0) == 0:
                    if mousex+x > 0 and mousex+x < arr.shape[0] and mousey+y > 0 and mousey+y < arr.shape[1]:
                        arr[mousex+x,mousey+y]=selected
    newArr = arr.copy()
    for i, val in np.ndenumerate(arr):
        if not(val==0):
            screen.set_at(i, random.choice(objectIDs[val].color))
            objectIDs[val].Decide(i[0],i[1],arr,newArr)
    arr = newArr
    pg.display.flip()
    if timer % 30 == 0:
        print(clock.get_fps())
    timer += 1
    pg.event.pump()
    clock.tick(30)