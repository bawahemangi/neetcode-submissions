class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x,y,z=target

        x_found=False
        y_found=False
        z_found=False

        for a,b,c in triplets:
            if a>x or b>y or c>z:
                continue
            if a==x:
                x_found=True
            if b==y:
                y_found=True
            if c==z:
                z_found=True

        return x_found and y_found and z_found