def merge(customerData1, m, customerData2, n):
    # Initialize pointers for the last valid elements
    p1 = m - 1  # last valid element in customerData1
    p2 = n - 1  # last element in customerData2
    p = m + n - 1  # last position in merged array
    
    # Merge arrays from back to front
    while p1 >= 0 and p2 >= 0:
        if customerData1[p1] > customerData2[p2]:
            customerData1[p] = customerData1[p1]
            p1 -= 1
        else:
            customerData1[p] = customerData2[p2]
            p2 -= 1
        p -= 1
    
    # If elements remain in customerData2, copy them
    # (remaining elements in customerData1 are already in place)
    while p2 >= 0:
        customerData1[p] = customerData2[p2]
        p2 -= 1
        p -= 1
    
    return customerData1
