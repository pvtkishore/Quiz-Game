def quiz():
    score=0
    print("Welcome to quiz game!\n")
    
    a1=input("1. What is the capital of India?\n")
    if a1.lower()=="delhi":
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer! Correct answer is delhi")

    a2=input("2. Who is the father of computer?\n")
    if a2.lower()=="charles babbage":
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer! Correct answer is dcharles babbage")

    a3=input("3. What is 10.5//4?\n")
    if a3=="2.0":
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer! Correct answer is 2.0")

    a4=input("4. Strings are mutable or immutable?\n")
    if a4.lower()=="immutable":
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer! Correct answer is immutable")

    a5=input("Which keyword is used for function in Python language?\n")
    if a5.lower()=="def":
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer! Correct answer is  def")

    print("\nYour Final Score is:",score , "/5")






def main():
    while True:
        print("--------Quiz Game--------")
        print("1. Start Quiz.")
        print("2. Exit.")
        choice=int(input())
        match choice:
            case 1:
                quiz()
            case 2:
                print("ThankYou for Playing!")
            case _:
                print("Invaild choice.Try again.")



main()