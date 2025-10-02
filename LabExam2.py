import random

def TheMatingGame():     
    def flames_game(name1, name2):
        name1 = name1.replace(" ", "").lower()
        name2 = name2.replace(" ", "").lower()

        for char in name1[:]:
            if char in name2:
                name1 = name1.replace(char, "", 1)
                name2 = name2.replace(char, "", 1)
        count = len(name1) + len(name2)

        if count == 0: return "Not compatible! Single forever </3"
        flames = {"F": "Friendship", "L": "Love", "A": "Affection", "M": "Marriage", "E": "Enemy", "S": "Sibling"}
        
        keys = list(flames.keys())
        while len(keys) > 1:
            index = (count % len(keys)) - 1
            if index >= 0:
                keys.pop(index)
                keys = keys[index:] + keys[:index] 
            else: keys.pop() 
        return flames[keys[0]]

    print("\n--------------The Mating Game------------------")
    your_name = input("Enter your name: ")
    partner_name = input("Enter partner's name: ")
    print("Your Name Remaining: ")
    print("Crush Name Remaining: ")
    print("Count Remaining [Your Name]: ")
    print("Count Remaining [Crush Name]: ")
    print("Relationship:", flames_game(your_name, partner_name))


def EvaluationAndGradeReport():
    class gradingSystem:
        def __init__(self): 
            self.scores = []

        def add_score(self, score):
            if 0 <= score <= 100: self.scores.append(score)   
            elif score != -1: print(f"Ignored invalid grade: {score}")

        def average(self):
            if not self.scores: return 0
            return sum(self.scores) / len(self.scores)
        
        def point(self, average): return round(((100 - average) + 10) / 10, 2)
        
        def remarks(self, average):
            if average < 50: return "Dropped"
            elif average < 75: return "Failed"
            elif 75 <= average <= 79: return "Passed - Satisfactory"
            elif 80 <= average <= 84: return "Passed - Good"
            elif 85 <= average <= 89: return "Passed - Average"
            elif 90 <= average <= 99: return "Passed - Very Good"
            elif average == 100: return "Passed - Excellent"
            else: return "Invalid"
            
        def show_results(self):
            if not self.scores:
                print("No valid scores entered")
                return
            
            print("Scores entered:", self.scores)
            average = self.average()     
            point = self.point(average)  
            remarks = self.remarks(average)  

            print(f"Average Score: {average:.2f}")
            print(f"Point Grade: {point}")
            print(f"Remarks: {remarks}")

    print("\n----------------Evaluation and Grade Report-----------------")
    grading = gradingSystem()
    try: 
        while True:
            score = int(input("Enter score: "))
            grading.add_score(score)
            if score <= -1: 
                grading.show_results()
                break
    except ValueError: print("Invalid input! Please enter a number.")
        

def LotteryGame():
    class lotteryGame:
        def __init__(self):
            self.winning_numbers = set(random.sample(range(1, 61), 6))

        def play(self, playerNumbers):
            playerSet = set(playerNumbers)

            match = self.winning_numbers.intersection(playerSet)

            if len(match) == 6: prize = 1_000_000 
            else: prize = len(match) * 1000 

            print(f"Winning Numbers: {sorted(self.winning_numbers)}")
            print(f"Your Numbers:   {sorted(playerSet)}")
            print(f"Matches: {len(match)} {sorted(match)}")
            print(f"Prize: ₱{prize:,}")
            return prize

    print("\n---------------Lottery Games----------------------")
    playerNumbers = []
    print("Enter 6 numbers between 1 and 60:")
    while len(playerNumbers) < 6:
        try:
            num = int(input(f"Number {len(playerNumbers)+1}: "))
            if 1 <= num <= 60 and num not in playerNumbers: playerNumbers.append(num)
            else: print("Invalid or duplicate number. Try again.")
        except ValueError: print("Please enter a valid number.")

    game = lotteryGame()
    game.play(playerNumbers)

def main():
    while True:
        choice = int(input("\nChoose a Program you want to run! \n[1] The Mating Game \n[2] Evaluation and Grade Report \n[3] Lottery Games \n[4] Exit Program \nChoice: "))
        if choice == 1:TheMatingGame()
        elif choice == 2: EvaluationAndGradeReport()
        elif choice == 3: LotteryGame()
        elif choice == 4:
            print("--------------------END---------------------") 
            break
        else: print("Invalid Input, Pls try again! ")
main()