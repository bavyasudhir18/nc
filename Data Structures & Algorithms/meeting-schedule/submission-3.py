"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intv = []
        s=0
        for i in intervals:
            a = [i.start, i.end, s]
            intv.append(a)
            s+=1
        print(intv)
        intv = sorted(intv)
        print(intv)
        for i in intv:
            for j in intv:
                if i[2]==j[2] and i==j:
                    continue
                elif i[2]!=j[2] and i[0]==j[0] and i[1]==j[1]:
                    return False
                elif i[0] > j[0] and i[0] < j[1]:
                    return False
                elif i[1] > j[0] and i[1] < j[1]:
                    return False
        return True