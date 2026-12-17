class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count=Counter(hand)
        for card in sorted(count):
            if count[card]>1:
                freq=count[card]

                for i in range(groupSize):
                    if count[card]<freq:
                        return False
                    count[card+i]-=freq
        return True