from abc import ABC, abstractclassmethod

class Criterion(ABC):
    def __init__(self,name):
        self.name = name
    @abstractclassmethod
    def judge(self, value):
        pass

    def evaluate(self, value):
        result = self.judge(value)
        if result:
            status = "PASS"
        else:
            status = "FAIL"
        print(f"[{status}] {self.name}: {value}")
        result = result
        return result
class MinWordsCriterion(Criterion):
    def __init__(self, min_words):
        self.min_words = min_words
        self.name = f"MinWords({min_words})"

    def judge(self, value):
        result = len(value.split()) >= self.min_words
        return result
    
class MaxLengthCriterion(Criterion):
    def __init__(self, max_len):
        self.max_len = max_len
        super().__init__(f"MaxLength({max_len})")

    def judge(self, value):
        result = len(value) <= self.max_len
        return result
    
class ReviewField:
    def __init__(self, field_name):
        self.field_name = field_name
        self.criteria = []

    def add_criterion(self, criterion):
        self.criteria.append(criterion)

    def moderate(self, value):
        print("Checking:", value)
        all_passed = True

        for criterion in self.criteria:
            result = criterion.judge(value)
            print(criterion.name, result)
            if result == False:
                all_passed = False

        result = all_passed
        return result
    

review = ReviewField('comment')
review.add_criterion(MinWordsCriterion(3))
review.add_criterion(MaxLengthCriterion(50))
# review.add_criterion(NoBannedWordsCriterion(['spam', 'fake']))
# review.add_criterion(EndsWithPunctuationCriterion())

valid1 = review.moderate('Great product overall!')
print(f'Valid: {valid1}')
print()

valid2 = review.moderate('ok')
print(f'Valid: {valid2}')
print()

valid3 = review.moderate('This is spam content')
print(f'Valid: {valid3}')
print()

# review.show_report()

# try:
#     c = Criterion('test')
# except TypeError:
#     print('Cannot instantiate abstract class')   
    
