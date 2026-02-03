class employ:
    def __init__(self):
        print("employ created")

    def __del__(self):
        print("destructor called")

def Create_obj():
    print("making object...")
    obj = employ()
    print("function end....")
    return obj 

print("calling create_obj() function...")

obj = Create_obj()
print("program end...")