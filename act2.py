class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructer called  ")

def create_obj():
    print("making object")
    obj=employee()
    print("function end")
    return obj

print("calling created obj function")
obj=create_obj()
print("program end")