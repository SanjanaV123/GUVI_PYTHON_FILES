try:
    d = {'a':'apple'}
    print(d['b'])
    
except IndexError:
    print("index is wrong")    
except NameError:
    print("there is no error in variable")    
except KeyError:
    print("key is wrong")
    