class employee():
    def __init__(self):
        print("Employee created.")
    
    def __del__(self):
        print("Destructor called.")

def create_obj():
    print("Making an oject.")
    obj = employee()
    print("Object created.")
    print("Function end.")
    return obj

print("Calling create_obj function.")
obj = create_obj()
print("Program ends.")