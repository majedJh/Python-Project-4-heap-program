__author__ = "9078084, Aljajeh"
# Made with no ai <3
import tree_heap

def read_input():
    """takes a group of numbers from the user,
    validates the input and return list of those numbers if valid"""

    while True:
        inputList = input("enter the nums in the format 1 2 3 ... n e.g. 1 2 5 9: ").split()
        isValidInput = True
        for i in inputList:
            if not i.isdigit():
                isValidInput = False
                print("invalid input, please try again")
                break
        if isValidInput:
            return inputList

if __name__ == "__main__":
    values = read_input()
    # testValues1 = read_input()
    # testValues2 = read_input()
    # testValues3 = read_input()
    print(values)
    # print(testValues1)
    # print(testValues2)
    tree_heap.heap_type(values)
    tree_heap.draw_tree(values)
