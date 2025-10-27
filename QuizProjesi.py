class Question:
    def __init__(self,text,choices,answer):
        self.text=text
        self.choices=choices
        self.answer=answer
    def checkAnswer(self,answer):
        return self.answer==answer
class  Quiz:
    def __init__(self,questions):
        self.questions=questions
        self.score=0
        self.questionIndex=1
    def getQuestion(self):
        return self.questions[self.questionIndex]
    def displayQuestions(self):
        question=self.getQuestion()
        print(f"Soru {self.questionIndex + 1}: {question.text}")

        for q in question.choices:
            print("-"+q)
        answer=input("Cevap: ")
        print(question.checkAnswer())

q1=Question("Beşgenin iç açılar toplamı kaçtır?",["A-)540","B-)270","C-)360","D-)180"],"A")
q2=Question("En kolay programlama dili hangisidir?",["A-)Java","B-)C#","C-)Python","D-)Javascript"],"C")
q3=Question("Dünyanın en uzun nehri hangisidir?",["A-)Amazon ","B-)Nil","C-)Mississippi","D-)Yangtze"],"B")
q4=Question("Mona Lisa tablosu hangi ünlü ressama aittir?",["A-)Vincent van Gogh ","B-)b) Pablo Picasso","C-)Leonardo da Vinci","D-) Claude Monet"],"C")
q5=Question("Hangi gezegenin etrafında en fazla uydu (doğal uydu) bulunmaktadır?",["A-)Mars","B-)Satürn","C-)Jüpiter","D-)Neptün"],"C")
questions=[q1,q2,q3,q4,q5]

quiz=Quiz(questions)
quiz.displayQuestions()
