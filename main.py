class StringReverse:
    def __init__(self, text):
        self.text = text

    def reverse(self):
        return " ".join(self.text.split()[::-1])

# Example
print(StringReverse("I love Python").reverse())
