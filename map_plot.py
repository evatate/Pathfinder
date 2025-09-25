# filename: map_plot.py
# Author: Eva Tate
# Course: CS1
# Date: November 10, 2023
# Purpose: To draw image of Dartmouth map and circles at each building
# with lines to adjacent building using a vertex dictionary and print a path from one building
# to another

from cs1lib import *
from load_graph import *
from bfs import *

# image width and height
WIDTH = 1012
HEIGHT = 811

vertex_dict = create_vertex_dictionary("dartmouth_graph.txt")

image = load_image("dartmouth_map.png")

# initially sets start and end to none
start_vertex = None
goal_vertex = None


# function takes in user click at x, y location
def mouse_clicked(mx, my):
    global start_vertex

    # goes through vertices and checks if user had clicked them
    # if clicked, sets clicked vertex as start vertex
    for vertex in vertex_dict:
        if vertex_dict[vertex].is_clicked(mx, my):
            start_vertex = vertex_dict[vertex]
            break


# function tracks as user moves mouse to x, y location
def mouse_hover(mx, my):
    global goal_vertex

    # updates goal vertex as mouse moves to new vertices
    for vertex in vertex_dict:
        if vertex_dict[vertex].is_clicked(mx, my):
            goal_vertex = vertex_dict[vertex]
            break


# function takes list of vertices between start_vertex and end_vertex as parameter
# and draws a path between them
def draw_path(path):

    # loops through path list drawing a line from each vertex to the next vertex in list
    for i in range(len(path) - 1):
        curr_vertex = vertex_dict[path[i]]
        next_vertex = vertex_dict[path[i + 1]]

        curr_vertex.draw_vertex(0, 0, 1)
        curr_vertex.draw_edge(next_vertex, 0, 0, 1)
        next_vertex.draw_vertex(0, 0, 1)


def my_draw():

    # sets map image to the background
    clear()
    draw_image(image, 0, 0)

    # if start vertex and end vertex have been set, calls breadth-first search function that returns
    # list of vertices between end and start. if path exists between end and start, draws it on map
    if start_vertex != None and goal_vertex != None:
        path = bfs(start_vertex, goal_vertex)
        if path != None:
            draw_path(path)


start_graphics(my_draw, width=WIDTH, height=HEIGHT, mouse_press=mouse_clicked, mouse_move=mouse_hover)