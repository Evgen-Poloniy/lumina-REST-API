# Class for errors in adapter, service and handler layers
class Error:
    def __init__(self, msg: str = None):
        self.msg = msg

        if msg is not None:
            self.err = True
        else:
            self.err = False
