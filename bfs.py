# filename: map_plot.py
# Author: Eva Tate
# Course: CS1
# Date: November 11, 2023
# Purpose: To draw a path connecting the start and goal vertices

from collections import deque

def bfs(start, goal):

    # if start and end are the same returns the start
    if start == goal:
        return [start]

    # creates doubled-ended queue with start as the first item
    q = deque()
    q.append(start)

    # creates backpointers dictionary
    backpointers = {}
    backpointers[start] = None

    # loops through queue and returns list of vertices between start and end vertex
    while len(q) != 0:
        curr_vertex = q.popleft()

        # when goal vertex is reached, adds backpointers to list and returns path list
        if curr_vertex == goal:
            path = []
            while curr_vertex:
                path.insert(0, curr_vertex.name)
                curr_vertex = backpointers[curr_vertex]

            return path

        # adds adjacent vertex to queue if it hasn't been visited and adds it to backpointers dictionary
        for adj_vertex in curr_vertex.adj_list:
            if adj_vertex not in backpointers:
                q.append(adj_vertex)
                backpointers[adj_vertex] = curr_vertex

    return None