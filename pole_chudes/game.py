class PoleChudes:
    def __init__(self, word):
        self.word = word.upper()  

    def guess_letter(self, letter):
        return letter.upper() in self.word
