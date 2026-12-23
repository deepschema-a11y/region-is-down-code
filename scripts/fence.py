"""fence.py - a writer may write only while it holds the current epoch."""
class Store:
    def __init__(self):
        self.epoch, self.rows = 1, []

    def promote(self):
        self.epoch += 1
        return self.epoch

    def write(self, row, epoch):
        if epoch != self.epoch:
            return False
        self.rows.append(row)
        return True

if __name__ == "__main__":
    s = Store()
    old = s.epoch
    new = s.promote()
    print(s.write("late", old), s.write("ok", new))
