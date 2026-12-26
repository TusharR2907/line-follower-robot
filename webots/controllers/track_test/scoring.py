from math import hypot

class Lap:
    """Project the axle onto the closest finite centreline segment, including gaps."""
    def __init__(self, points):
        self.segments = []
        self.length = 0
        for (x,y),(a,b) in zip(points,points[1:]):
            length = hypot(a-x,b-y)
            self.segments.append((x,y,(a-x)/length,(b-y)/length,length,self.length))
            self.length += length
        self.previous = self.progress = self.gate = 0

    def sample(self, x, y):
        best = float("inf")
        for a,b,u,v,length,offset in self.segments:
            dx,dy = x-a,y-b
            along = max(0,min(length,dx*u+dy*v))
            distance = hypot(dx-u*along,dy-v*along)
            if distance < best:
                best, s = distance, offset+along
        # Unwrap arc length at the start so reversing cannot earn a lap.
        delta = s-self.previous
        if delta > self.length/2:
            delta -= self.length
        elif delta < -self.length/2:
            delta += self.length
        self.previous = s
        self.progress += delta
        if self.progress >= (self.gate+1)*self.length/4-1e-9 and best <= .06 and delta > 0:
            self.gate += 1
        return best*1000
