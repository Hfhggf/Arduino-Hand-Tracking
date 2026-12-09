import math


def angle(a, b, c):
    """Angle ABC in degrees; coordinates must share the same scale."""
    u = tuple(x-y for x, y in zip(a, b))
    v = tuple(x-y for x, y in zip(c, b))
    norm = math.sqrt(sum(x*x for x in u)*sum(x*x for x in v))
    if norm == 0:
        return 0
    cosine = sum(x*y for x,y in zip(u,v))/norm
    return math.degrees(math.acos(max(-1, min(1, cosine))))


def finger_states(points):
    """Thumb, index, middle, ring, little finger (heuristic)."""
    thumb = angle(points[2], points[3], points[4]) > 155 and angle(points[5], points[2], points[4]) > 65
    fingers = [angle(points[i], points[i+1], points[i+2]) > 155 and
               angle(points[i+1], points[i+2], points[i+3]) > 150
               for i in (5, 9, 13, 17)]
    return (thumb, *fingers)


def encode(states):
    if len(states) != 5:
        raise ValueError('Five finger states required')
    return (''.join('1' if state else '0' for state in states)+'\n').encode('ascii')
