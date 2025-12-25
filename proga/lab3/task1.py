class my_genn:
    def send(self, max):
        a = 0
        b = 1
        count = 2
        list = [a, b]
        while count < max:
            a, b = b, a + b
            list.append(b)
            count += 1
        print(list)


gen = my_genn()
gen.send(8)