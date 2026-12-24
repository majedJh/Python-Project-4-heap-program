__author__ = "9078084, Aljajeh"
# Made with no ai <3

import math
import turtle

def printisStrictMonotone(isStrictMonotone):
    """"prints whether a heap is a strict monotone or not, returns none"""
    if isStrictMonotone:
        print("Strict monotone")
    else:
        print("Not strict monotone")

def heap_type(values):
    """Prints the type of a given tree, returns none"""

    # validating if the given argument is a list
    if type(values) is not list:
        print("not valid tree/list")
        return

    valuesLen = len(values)

    # validating if the given list is empty
    if not valuesLen:
        print("empty tree/list")
        return

    # validating if the given list consists only from integers
    tempK = 0
    for i in values:
        if not str(i).isdigit():
            print("not valid tree/list")
            return
        else:
            values[tempK] = int(values[tempK])
        tempK += 1

    if valuesLen == 1:
        print("tree has only one element => min & max heap")
        return
    isMinHeap = isMaxHeap = isStrictMonotone = True

    for k in range(valuesLen):
        if 2 * k + 1 < valuesLen:
            if values[k] > values[2 * k + 1]:
                isMinHeap = False
            elif values[k] == values[2 * k + 1]:
                isStrictMonotone = True
            else:
                isMaxHeap = False
        if 2 * k + 2 < valuesLen:
            if values[k] > values[2 * k + 2]:
                isMinHeap = False
            elif values[k] == values[2 * k + 2]:
                isStrictMonotone = False
            else:
                isMaxHeap = False

    match(isMinHeap, isMaxHeap):
        case True, True:
            # in case of a tree with all same elements e.g. [1,1,1]
            print("Tree is min & max heap", end=" ")
            printisStrictMonotone(isStrictMonotone)
        case True, False:
            print("Tree is min heap", end=" ")
            printisStrictMonotone(isStrictMonotone)
        case False, True:
            print("Tree is max heap", end=" ")
            printisStrictMonotone(isStrictMonotone)
        case False, False:
            print("Tree is not a heap")

def draw_tree(values):
    """"draws a given tree, returns none"""
    if not values:
        return
    pen = turtle.Turtle()
    pen.speed(10)
    pen.hideturtle()
    screen = pen.getscreen()
    screen.screensize(2000, 2000)

    radius = 15
    fontsize = 12
    start_dx = 300
    current_x = 0
    leftmax_x = 0
    dx = start_dx
    start_y = 275
    base_dy = 50
    current_y = start_y

    treeDepth = int(math.log2(len(values)))
    currentLevel = 1
    centers = [(0, start_y)]

    # following y - radius and y - fontsize // 2 found on a stackoverflow thread page 
    # applied to draw the circle exactly around my center and to write right in the center

    drawCircle(pen, current_x, current_y - radius, radius) 
    drawNum(pen, values[0], current_x, current_y - fontsize // 2)

    remainingNodes = len(values) - 1

    while currentLevel <= treeDepth and remainingNodes != 0:
        current_y -= base_dy
        leftmax_x -= dx 
        current_x = leftmax_x

        for k in range(2 ** currentLevel - 1, min(2 ** (currentLevel + 1) - 1, len(values))):
            # used the min to not get an error if the bottom level isn't full, hint from ai
            remainingNodes -= 1 
            drawCircle(pen, current_x, current_y - radius, radius)
            drawNum(pen, values[k], current_x, current_y - fontsize // 2)
            centers.append((current_x, current_y))
            draw_arrow(pen, centers[(k - 1) // 2], (current_x, current_y), radius)
            # k - 1 // 2 from python doc
            current_x = current_x + 2 * dx

        dx /= 2
        currentLevel += 1

    turtle.Screen().exitonclick()


def drawCircle(pen, x, y, radius=10):
    """"draws a circle around a given point with a given radius"""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.circle(radius)

def drawNum(pen, value, x, y):
    """writes a value in a certain given postion"""
    pen.penup()
    pen.goto(x, y)
    pen.write(value, align="center")


def draw_arrow(pen, start, end, radius, head=12):
    """Draws an arrow from circle to circle with an open arrow head.

    start and end are the centers of the two nodes, radius is the
    radius of the node circles, head is the length of the arrow head.
    """
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = math.hypot(dx, dy)
    # unit vector in the direction of the arrow
    ux = dx / length
    uy = dy / length
    # start and end of the line on the border of the circles
    line_start = (start[0] + ux * radius, start[1] + uy * radius)
    line_end = (end[0] - ux * radius, end[1] - uy * radius)

    pen.penup()
    pen.goto(line_start)
    pen.pendown()
    pen.goto(line_end)

    # the two strokes of the head are turned by +-155 degrees

    angle = math.atan2(dy, dx)
    for turn in (math.radians(155), math.radians(-155)):
        pen.goto(line_end[0] + head * math.cos(angle + turn),
                 line_end[1] + head * math.sin(angle + turn))
        pen.goto(line_end)


# testing

if __name__ == "__main__":
    heap_type([1, 5, 3, 2, 5, 1, 9])
    heap_type([1, 2, 3, 4, 5])
    heap_type([1, 1, 1, 1])
    heap_type([10, 300, "orfgl"])

    testTurtle = turtle.Turtle()
    drawCircle(testTurtle, 10, 20)
    drawCircle(testTurtle, 50, -50, 10)
    drawCircle(testTurtle, 10, 100, 15)

# just testing they are not supposed to be centered or in the circles

    drawNum(testTurtle, 5, 10, 20)
    drawNum(testTurtle, 102, -50, 10)
    drawNum(testTurtle, 10, 15, 15)
