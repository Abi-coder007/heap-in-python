import heapq
l_list = []
heapq.heappush(l_list,4)
heapq.heappush(l_list,3)
heapq.heappush(l_list,2)
heapq.heappush(l_list,1)
print(l_list)
min_value = heapq.heappop(l_list)
print(min_value)

print(l_list)
print("the minimum value is",min_value)

'''
[1, 2, 3, 4]
1
[2, 4, 3]
the minimum value is 1
'''