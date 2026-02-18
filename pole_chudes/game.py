class PoleChudes:
    def __init__(self, word):
        self.word = word.upper()
        self.guessed_letters = set()
        self.attempts_left = 6

    def guess_letter(self, letter):
        letter = letter.upper()
        self.guessed_letters.add(letter)
        if letter not in self.word:
            self.attempts_left -= 1
        return letter in self.word

    def get_masked_word(self):
        return ''.join([c if c in self.guessed_letters else '_' for c in self.word])

    def is_won(self):
        return all(c in self.guessed_letters for c in self.word)

    def is_lost(self):
        return self.attempts_left <= 0