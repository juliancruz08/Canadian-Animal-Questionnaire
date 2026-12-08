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
def ask_question(question, question_type, reverse=False):
    print(f"\n{question})
    
    if question_type== "A":
        print("1. Strongly Disagree")
        print("2. Disagree")
        print("3. Agree")
        print("4. Strongly Agree")
    elif question_type== "L":
        print("1. Very Unlikely")
        print("2. Unlikely")
        print("3. Likely")
        print("4. Very likely")
        
    while True:
        answer = input( "Enter answer 1-4): ").strip()
        if answer in ("1", "2", "3", "4"):
            points = int(answer)
            return (5 - points) if reverse else points
        else:
            print("Answer is invalid, Select between 1 and 4.")
            
def run_likert_section():
    score_A= 0
    score_B= 0
    score_C= 0
    questions_asked = 3 # Always asks the first 3 questions       
    
    print("\n--- Section 2: Likert Questions ---")
    print("Select answer on likelihood (L), and agreement on the question (A) from 1-4")
        
    score_A += ask_question("1.You would rather read the instructions twice than jump in and figure it out (A)", "A", True)
    score_A += ask_question("2.You trust your “gut instinct” when making big, or serious decisions (A)", "A")                     
    score_A += ask_question("3.You often narrate your thoughts aloud to yourself when alone (L)", "L")                      
                           
    print("\nSubset A points:", score_A)
         
    if score_A >= 6: 
        print(" Moderately Social Questions Unlocked!")
        questions_asked += 3
               
        score_B += ask_question("Heavy course loads and deadlines motivate you rather than stressing you out (A)", "A")
        score_B += ask_question("When something doesn’t go to plan you get frustrated and upset (A)", "A", True)
        score_B += ask_question("After an argument/fight, you immediately work things out and forgive/apologize (L)", "L")
               
        print("\nSubset B points:", score_B)
               
        if score_B >= 9:
            print("Final stage unlocked! Extrovert Questions Unlocked!")
            questions_asked += 4
               
               
            score_C += ask_question("When you have a good idea, you immediately tell your peers/friends (A)", "A")
            score_C += ask_question("A fast paced and busy day makes you feel alive rather than stressed and drained (A)", "A")
            score_C += ask_question("In a tough situation, you stay positive rather than shutting down (A)", "A")
            score_C += ask_question("You tend to lead group projects and assignments (L)", "L")
               
            print("\nSubset C points:", score_C)  
    total_points = score_A + score_B + score_C
    min_possible = questions_asked * 1
    max_possible = questions_asked * 4

    return total_points, min_possible, max_possible
        
# Test block for if any groupmates sections break
if __name__ == "__main__":
  score, min_pts, max_pts = run_likert_section()
  percent = round(((score - min_pts) / (max_pts - min_pts)) * 100, 1)
  print(f"\nSection 2 Test Result: {score}/{max_pts} pts ({percent}%)")

# JULIAN SECTION 3
import random # This is supposed to shuffle the answer choices randomly

# This function is supposed to ask a "pick your favourite" question and return it's point value
def ask_favourite_question(question_text, weighted_options):
  # makes a copy of the options and shuffles them so the highest point answer isn't always 4
  shuffled = weighted_options.copy()
  random.shuffle(shuffled)

  # This function keeps asking until the user enters a valid number
  while True:
    print(f"\n{question_text}")
    for i, (option_text, _) in enumerate(shuffled, start=1):
      print(f" {i}. {option_text}")
  
    choice = input(f"Enter a number (1-{len(shuffled)}): ").strip()
    if choice.isdigit():
      choice_num = int(choice)
      if 1 <= choice_num <= len(shuffled):
        return shuffled[choice_num - 1][1]
    print(f"Invalid input, Please enter a number between 1 and {len(shuffled)}.")

# Questions: 1-4 in order of most introverted to extroverted
fav_subset_a = [
  ("Pick your favourite type of weather:", [
    ("A light drizzle", 1),
    ("A gentle snowing with no wind", 2),
    ("A clear summer day with no clouds", 3),
    ("A dark and heavy thunderstorm", 4)
  ]),

  ("What would you have for breakfast if you could choose?", [
    ("Granola and yogurt", 1),
    ("Avocado Toast with fried eggs", 2),
    ("A stacked breakfast burrito", 3),
    ("A full plate of pancakes, bacon, and hashbrowns", 4)
  ]),

  ("Which café drink do you like the most?", [
    ("A warm herbal tea", 1),
    ("Matcha latte", 2),
    ("Iced caramel macchiato", 3),
    ("Double espresso or a cold brew", 4)
  ]),
]

fav_subset_b = [
  ("Which type of landscape do you like the most?", [
    ("A silent misty forest", 1),
    ("A snowy alpine ridge", 2),
    ("A winding river valley", 3),
    ("Crashing waves on a rocky beach", 4)
  ]),

  ("What types of games do you like the most?", [
    ("A calm singleplayer game (Minecraft, Animal Crossing, etc.)", 1),
    ("A strategy/puzzle game (Chess, Guess who)", 2),
    ("A social group game (Mario Kart/Mario Party)", 3),
    ("A competitive fast paced game (Soccer, Fortnite)", 4)
  ]),

  ("Which of these options would be your ideal outdoor activity?", [
    ("Kayaking on a clear lake", 1),
    ("Birdwatching or Photography", 2),
    ("Mountain biking", 3),
    ("Wake surfing or whitewater rafting", 4)
  ]),
]

fav_subset_c = [
  ("Which of these places would you go to study?", [
    ("Your own bedroom", 1),
    ("The campus library", 2),
    ("A busy Starbucks", 3),
    ("A friend’s house", 4)
  ]),

  ("What does your ideal Saturday night look like?", [
    ("Cozied up in your bed with a movie", 1),
    ("A late-night drive or walk", 2),
    ("A board/video game with your friends", 3),
    ("A live concert or a house party", 4)
  ]),

  ("What’s your ideal role in a group project?", [
    ("Researcher – immediately jumping into the assignment and researching the foundation of the project", 1),
    ("Builder – takes the foundation and creates the framework for the assignment, like a fully formatted slideshow for example", 2),
    ("Problem solver – fixes any issues or mistakes in the writing", 3),
    ("Speaker – the leading voice in any presentation", 4)
  ]),

("What’s your ideal vacation?", [
    ("A lakeside cabin and no planned activities aside from relaxing", 1),
    ("A history trip full of monuments and museums", 2),
    ("A scenic road trip with fun activities at each stop", 3),
    ("A full-blown adventure backpacking with friends in a foreign country", 4)
  ]),
]

#Function that runs through my question set and picks which subsets of questions to ask the test taker
def run_favourites_section():
  print("\n--- PART3: PICK YOUR FAVOURITE ---")
  earned = 0 # This is the total points the user scores in this question section
  min_possible = 0 # This is the lowest possible score for the questions asked
  max_possible = 0 # This is the highest possible score for the questions asked

  #Function that ensures the 3 introverted set of questions are asked in subset A
  subset_a_score = 0
  for question, options in fav_subset_a:
    points = ask_favourite_question(question, options)
    subset_a_score += points
    min_possible += 1
    max_possible += 4
  
  earned += subset_a_score
  
  #Function that then will skip the more extroverted questions if the subset A score is low
  if subset_a_score <= 5:
    print("\n[Branch] Wrapping up your results..")
  elif subset_a_score <=8:
    #For the moderate score code (asks subset B only)
    for question, options in fav_subset_b:
      earned += ask_favourite_question(question, options)
      min_possible += 1
      max_possible += 4
  else:
      for question, options in fav_subset_b + fav_subset_c:
        earned += ask_favourite_question(question, options)
        min_possible += 1
        max_possible += 4
  
  #This should send the section's score totals back to the main program
  return earned, min_possible, max_possible

#This is an independent tester function, and if it's correct it should be able to test my sections code independently if another area outside my section is broken
if __name__ == "__main__":
  score, min_pts, max_pts = run_favourites_section()
  percent = round(((score - min_pts) / (max_pts - min_pts)) * 100, 1)
  print(f"\nSection Test Result: {score}/{max_pts} pts ({percent}%)")

#SU SECTION 4

# Calculation Section
def calculate_total_score(tf_result, likert_result, favourite_result):

    # Get scores from each section

    tf_score, tf_min, tf_max = tf_result

    likert_score, likert_min, likert_max = likert_result

    favourite_score, favourite_min, favourite_max = favourite_result

    # Calculate total earned points
    total_score = tf_score + likert_score + favourite_score

    # Calculate minimum and maximum possible points
    minimum_score = tf_min + likert_min + favourite_min

    maximum_score = tf_max + likert_max + favourite_max

    # Calculate overall percentage
    percentage = ((total_score - minimum_score)/ (maximum_score - minimum_score)) * 100

    # Display final results
    print("\n========== FINAL RESULTS ==========")

    print("True or False Score:", tf_score)
    print("Likert Scale Score:", likert_score)
    print("Favourite Score:", favourite_score)

    print("-----------------------------------")

    print("Total Score:", total_score)
    print("Minimum Possible Score:", minimum_score)
    print("Maximum Possible Score:", maximum_score)

    print("Overall Percentage:", round(percentage, 2), "%")

    print("===================================")

    return total_score, percentage


