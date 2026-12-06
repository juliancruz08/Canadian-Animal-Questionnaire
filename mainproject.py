# METHMINI SECTION 1
def get_points(question, reverse=False):
    print(question)
    answer = input("enter True or False: ").strip().lower()

    if answer == "true":
        return 1 if reverse else 2
    elif answer == "false":
        return 2 if reverse else 1
    else:
        print("Invalid answer. Please enter True or False")
        return get_points(question, reverse)

def run_true_false_section():
    print("WELCOME TO THE ANIMAL PERSONALITY TEST!!")
    print("FIGURE OUT WHICH ANIMAL SUITS YOU THE BEST?")
    print("------------------------------------------------------")
    print("Truth or False Questions")
    print("------------------------------------------------------")

    introverted = 0
    moderately_social = 0
    extroverted = 0
    questions_asked = 3 # so it always asks the first 3 questions

    introverted += get_points("1. Your average day is planned from the start.", True)
    introverted += get_points("2. You prefer sticking to the same meal at a restaurant.", True)
    introverted += get_points("3. You would take a paved path over an unmarked trail.", True)

    if introverted <= 3:
        print("\nSkipping ahead to the next section...")
    elif introverted == 4:
        questions_asked += 3
        moderately_social += get_points("4. You enjoy exploring and camping in remote wilderness.")
        moderately_social += get_points("5. You would rather spend a weekend indoors.", True)
        moderately_social += get_points("6. You enjoy competition and winning is important to you.")
    else:
        questions_asked += 7
        moderately_social += get_points("4. You enjoy exploring and camping in remote wilderness.")
        moderately_social += get_points("5. You would rather spend a weekend indoors.", True)
        moderately_social += get_points("6. You enjoy competition and winning is important to you.")

        extroverted += get_points("7. You always say what is on your mind.")
        extroverted += get_points("8. You are usually the one who plans meetups.")
        extroverted += get_points("9. You say yes to spontaneous meetups.")
        extroverted += get_points("10. Social events leave you feeling energized.")


    # Function to calculate total points and the normalized percentage (0-100%)
    total_points = introverted + moderately_social + extroverted
    minimum_points = questions_asked
    maximum_points = questions_asked * 2
    percentage = ((total_points - minimum_points) / (maximum_points - minimum_points)) * 100
    
    print("\n--- FINAL RESULTS FOR SECTION 1---")
    print("Introverted Points:", introverted)
    print("Moderately Social Points:", moderately_social)
    print("Extroverted Points:", extroverted)
    print("Total Points:", total_points, "/", maximum_points)
    print("Overall Percentage:", round(percentage, 2), "%")
    
    return total_points, minimum_points, maximum_points

# Independant test block for incase another groupmates section is broken
if __name__ == "__main__":
    run_true_false_section()


# JASON SECTION 2


# JULIAN SECTION 3


#SU SECTION 4
