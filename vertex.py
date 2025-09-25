# filename: vertex.py
# Author: Eva Tate
# Course: CS1
# Date: November 10, 2023
# Purpose: To create a Vertex class that draws a circle to represent
# vertex building and lines to adjacent vertices (other buildings)

from cs1lib import *

RADIUS = 5

class Vertex:
    def __init__(self, name, x, y):
        # building names, locations at (x, y), and adjacent buildings
        self.name = name
        self.x = int(x)
        self.y = int(y)
        self.adj_list = []

    def __str__(self):
        adj_names = ""  # stores names of adjacent building
        i = 0

        # adds each adjacent vertex name to string
        for adj_vertex in self.adj_list:
            adj_names += adj_vertex.name

            # doesn't add comma for last item
            if i != len(self.adj_list) - 1:
                adj_names += ", "
                i += 1

        return (self.name + "; " + "Location: " + str(self.x) + ", " + str(self.y) + "; " + "Adjacent vertices: " + adj_names)

    def draw_vertex(self, r, g, b):
        # draws circle to represent building at x, y location
        set_fill_color(r, g, b)
        draw_circle(self.x, self.y, RADIUS)

    def draw_edge(self, other_vertex, r, g, b):
        # draws line from building to adjacent building
        set_stroke_width(3)
        set_stroke_color(r, g, b)
        draw_line(self.x, self.y, other_vertex.x, other_vertex.y)

    def draw_all_edges(self, r, g, b):
        # draws line from building to each adjacent building
        for vertex in self.adj_list:
            self.draw_edge(vertex, r, g, b)

    def is_clicked(self, clicked_x, clicked_y):
        # returns True if user clicks near the vertex
        return (self.x - 20 <= clicked_x and clicked_x <= self.x + 20) and (self.y - 20 <= clicked_y and clicked_y <= self.y + 20)