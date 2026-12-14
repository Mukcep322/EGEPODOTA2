for n in range(1,50):
    val = bin(n)[2:]

    val+=val[-1]
    

    if(val.count('1') % 2):
        val = val + '11'
    else:
        val = val + '00'
    
    total = int(val, 2)

    if(total > 90):
        print(n, total)
        
