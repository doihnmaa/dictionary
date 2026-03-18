from lecture6 import rectangle

def change_coords(x1, y1, x2, y2, dict):
    dict["coords"] = [[x1,y1], [x2,y2]]
    dict["width"] = abs(x1-x2)
    dict["height"] = abs(y1-y2)
    return dict
figures = {"width":10, "height":5, "color": "blue",
           "coords": [[0,5],[10,0]]}

rectangle = change_coords(1,7,4,2, rectangle)
print(rectangle)