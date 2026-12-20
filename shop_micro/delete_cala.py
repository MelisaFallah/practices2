

from itertools import product


data={}

def delete(product_id=int)->dict:

    global data
    if product_id  in data:
        res=data.pop(product_id)
        print(res)
        print(data)