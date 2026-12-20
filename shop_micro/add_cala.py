

data = {}
def add_product_id(cala_id:int,nam:str,brand:str,color:str,cpu:str,RAM:int,part_num:str,gheymat:int)->dict:
    global data 
    data[cala_id]={"name":nam,"brand":brand,"color":color,"cpu":cpu,"RAM":RAM,"part_number":part_num,"gheymat":gheymat}
    print(data)