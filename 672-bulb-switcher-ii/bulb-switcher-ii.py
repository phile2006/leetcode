class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        def b1(bulbs):
            lst = []
            for num in bulbs:
                if num == 1:
                    lst.append(0)
                else:
                    lst.append(1)
            return lst

        def b2(bulbs):
            lst = []
            for ind, num in enumerate(bulbs):
                if ind % 2 == 1:
                    if num == 1:
                        lst.append(0)
                    else:
                        lst.append(1)
                else:
                    lst.append(num)
            return lst

        def b3(bulbs):
            lst = []
            for ind, num in enumerate(bulbs):
                if ind % 2 == 0:
                    if num == 1:
                        lst.append(0)
                    else:
                        lst.append(1)
                else:
                    lst.append(num)
            return lst

        def b4(bulbs):
            lst = []
            for ind, num in enumerate(bulbs):
                if ind % 3 == 0:
                    if num == 1:
                        lst.append(0)
                    else:
                        lst.append(1)
                else:
                    lst.append(num)
            return lst


        bulbs = {tuple([1] * n)}
        for i in range(presses):
            new_set = set()
            for b in bulbs:
                new_set.add(tuple(b1(b)))
                new_set.add(tuple(b2(b)))
                new_set.add(tuple(b3(b)))
                new_set.add(tuple(b4(b)))
                bulbs = new_set
        return len(bulbs)

