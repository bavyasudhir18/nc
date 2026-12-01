"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intv=[]
        for i in intervals:
            a=[i.start, i.end]
            intv.append(a)
        intv=sorted(intv)
        for i in range(len(intv)-1):
            #print(intv[i+1][0], intv[i][1])
            if intv[i+1][0]<intv[i][1]:
                return False
        return True