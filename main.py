def quick_sort (integers):
    sorted_list = []
    
    pivot = 0
    i = 1
    lst1, lst2, lst3 = [],[],[]
    if len(integers) <= 1:
        return integers
    
    lst1 = quick_sort([x for x in integers if x < integers[pivot]])
    
    lst2 = [x for x in integers if x == integers[pivot]]
    
    lst3 = quick_sort([x for x in integers if x > integers[pivot]])
    
    return lst1 +lst2+lst3
print (quick_sort([20, 3, 14, 1, 5]))
print (quick_sort([87, 11, 23, 18, 18, 23, 11, 56, 87, 56]))