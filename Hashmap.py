class HashMap:
    def __init__(self):
        self.MAX = 10
        self.arr = [[] for i in range(self.MAX)]

    def hash_function(self,key):
        h = 0
        for char in key:
            h += ord(char)
            return h % self.MAX
        
    def __setitem__(self, key, val):
        h = self.hash_function(key)
        found = False
        for index, element in enumerate(self.arr[h]):
            if len(element) == 2 and element[0] == key:
                self.arr[h][index] = (key,val)
                found = True
                break
        if not found:
            self.arr[h].append((key,val))

    def __getitem__(self, key):
        h = self.hash_function(key)
        for element in self.arr[h]:
            if element[0] == key:
                return element[1]
    
    def __delitem__(self, key):
        h = self.hash_function(key)
        for index, element in enumerate(self.arr[h]):
            if element[0] == key:
                del self.arr[h][index]

if __name__ == '__main__':
    h1 = HashMap()
    h1['monday'] = 1
    h1['tuesday'] = 2
    h1['wednesday'] = 3
    h1['thursday'] = 4
    h1['friday'] = 5
    h1['saturday'] = 6
    h1['sunday'] = 7
    h1['holiday'] = 8
    
    del h1['wednesday']
    print(h1.arr)

