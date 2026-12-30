class Solution:
    def trafficSignal(self, timer: int) -> str:
        # can we use match case here?
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
