#a program to create a pygame window
import pygame
#initialize pygame
pygame.init()
#setup the pygame 
screeen= pygame.display.set_mode((400,500)) #width and height
#display the screen until user presses close
done=False
while not done:
    #clear the event queue 
    for event in pygame.event.get():
        #event=quit?
        if event.type==pygame.QUIT:
            #CLOSE
            pygame.quit()
    #make changes visible
    pygame.display.flip()