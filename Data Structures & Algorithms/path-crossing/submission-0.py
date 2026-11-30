class Solution:
    def isPathCrossing(self, path: str) -> bool:
        visited = {(0,0)}

        d = {"N":(0,1), "E":(1,0), "W":(-1,0), "S":(0,-1)}
        x,y = 0,0

        for char in path:
            dx, dy = d[char]
            x,y = x+dx, y+dy
            if (x,y) in visited:
                return True
            else:
                visited.add((x,y))
            

        return False
        