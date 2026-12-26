class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n = []
        count_dic = {}
        for i in bulbs:
            if i not in count_dic:
                count_dic[i] = 1
            else :
                count_dic[i] = count_dic.get(i)+1
        for key,value in count_dic.items():
            if value%2!=0:
                n.append(key)
        return sorted(n)
    
#     
# class Solution:
#     def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
#         on = set()
#         for b in bulbs:
#             if b in on:
#                 on.remove(b)
#             else:
#                 on.add(b)
#         return sorted(on)

print(Solution().toggleLightBulbs([10,30,20,10]))