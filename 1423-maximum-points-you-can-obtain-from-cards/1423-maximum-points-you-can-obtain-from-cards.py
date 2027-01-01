class Solution:
    def maxScore(self, cpt: list[int], k: int) -> int:
        lsum, rsum, msum = 0,0,0
        for i in range(k):
            lsum+=cpt[i]
        msum = lsum + rsum

        r = len(cpt) - 1
        for i in range(k-1, -1, -1):
            lsum -= cpt[i]
            rsum += cpt[r]
            r-=1
            msum = max(msum, lsum + rsum)

        return msum

