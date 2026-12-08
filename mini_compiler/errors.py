class CompilerError(Exception):
    def __init__(self, phase, message):
        self.phase = phase
        self.message = message
        Exception.__init__(self, phase + " Error: " + message)
