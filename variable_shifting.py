class Shifter:
    def __init__(self, values):
        self.values = values
        
    def shift_left(self):
        self.values = self.values[1:] + [self.values[0]]
        return self.values
    
def main():
    shifter = Shifter([1, 2, 3, 4])
    print("Shifted values:", shifter.shift_left())
    
if __name__ == "__main__":
    main()