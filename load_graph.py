# filename: load_graph.py
# Author: Eva Tate
# Course: CS1
# Date: November 10, 2023
# Purpose: To create a vertex dictionary from information in file

from vertex import Vertex

def create_vertex_dictionary(filename):
    vertex_dict = {}

    file = open(filename, "r")

    for line in file:
        info = line.split(";")
        vertex_name = info[0]
        x, y = info[2].split(", ")

        vertex = Vertex(vertex_name, x, y)
        vertex_dict[vertex_name] = vertex
    file.close()

    file = open(filename, "r")
    for line in file:
        info = line.split("; ")
        vertex_name = info[0]
        adj_vertices = info[1].split(", ")

        for adj_vertex_name in adj_vertices:
            adj_vertex = vertex_dict[adj_vertex_name]
            vertex_dict[vertex_name].adj_list.append(adj_vertex)

    file.close()

    return vertex_dict