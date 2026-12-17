class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        # devices per row
        # dpr = []
        prev = 0
        lasers = 0
        for i in range(0, len(bank)):
            # devices = 0
            # for j in bank[i]:
            #     if j == '1':
            #         devices+=1
            devices = bank[i].count('1')
            if devices > 0:
                lasers+= prev*devices
                prev = devices
        #     if devices == 0: continue
        #     dpr.append(devices)
        # for i in range(len(dpr)):
        #     if dpr[i] == 0 or i == len(dpr)-1:
        #         continue
        #     lasers+= dpr[i]*dpr[i+1]
        return lasers