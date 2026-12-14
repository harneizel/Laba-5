from abc import ABC, abstractmethod

# прокси
class Db(ABC):
    @abstractmethod
    def query(self, sql):
        pass

class RealDb(Db):
    def query(self, sql):
        print(sql)

class DbProxy(Db):
    def __init__(self, access):
        self.access = access
        self.db = RealDb()
    def query(self, sql):
        if self.access:
            self.db.query(sql)
        else:
            print("недоступно")

# мост
class Device(ABC):
    @abstractmethod
    def print(self, data):
        pass

class Monitor(Device):
    def print(self, data):
        print("монитор", data)

class Printer(Device):
    def print(self, data):
        print("принтер", data)

class Output(ABC):
    def __init__(self, device):
        self.device = device
    @abstractmethod
    def render(self, data):
        pass

class TextOut(Output):
    def render(self, data):
        self.device.print("текст " + data)

class PngOut(Output):
    def render(self, data):
        self.device.print("картинка " + data)

# адаптер
class Output:
    def out(self, mess):
        print(mess)

class Log(ABC):
    @abstractmethod
    def log(self, mess):
        pass

class LogA(Log):
    def __init__(self, logg):
        self.logg = logg
    def log(self, mess):
        self.logg.out(mess)

# прокси
a = DbProxy(True)
b = DbProxy(False)
a.query("SELECT * FROM users")
b.query("SELECT * FROM users")

# мост
a = TextOut(Monitor())
b = PngOut(Printer())
a.render("hello")
b.render("10111010")

# адаптер
a = Output()
b = LogA(a)
b.log("hello")
