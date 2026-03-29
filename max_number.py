#1  - Complete
def max_number():
    #find_max = ([4, 9, 1, 17, 2])   #Output : 17  
    find_max = ([-5, -9, -2, -12]) #Output :  -2  
    #find_max = ([42])  #Output : 42 

    max_num = find_max[0]

    for number in find_max:
        if number > max_num:
            max_num = number
        else:
            continue
    print(max_num)
max_number()