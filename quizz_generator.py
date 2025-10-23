import random
from pathlib import Path

capitals = capitals = { 'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona':
                        'Phoenix', 'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado':
                        'Denver', 'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida':
                        'Tallahassee', 'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise',
                        'Illinois': 'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines',
                        'Kansas': 'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge',
                        'Maine': 'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston',
                        'Michigan': 'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson',
                        'Missouri': 'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln',
                        'Nevada': 'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton',
                        'New Mexico': 'Santa Fe', 'New York': 'Albany', 'North Carolina': 'Raleigh',
                        'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
                        'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
                        'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee':
                        'Nashville', 'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont':
                        'Montpelier', 'Virginia': 'Richmond', 'Washington': 'Olympia', 
                        'West Virginia':'Charleston', 'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'
                        }


# generate 30 quiz file
for i in range(30):
    with open(f"quizzes/quiz{i+1}", "w", encoding="UTF-8") as quizz_file:
        quizz_file.write(f"Quiz Number {i+1}\n\n\n".rjust(15,"*"))



# generate the questions
files = Path("quizzes")
for file in files.glob("*"):
    questions = []
    for stat,capital in capitals.items():
        total_answer = f"what is the capital of {stat}: \n"
        question_answers = random.sample(list(capitals.values()),k=3)
        while capital in question_answers:
            question_answers = random.sample(list(capitals.values()),k=3)
        question_answers += [capital]
        random.shuffle(question_answers)
        i = 1
        for answer in question_answers:
            total_answer += f"{i}- {answer}\n"
            i+=1
        questions.append(total_answer)
    random.shuffle(questions)
    with open(file, "a", encoding="UTF-8") as file_obj:
         i = 1
         for question in questions:
             file_obj.write(f"{i}) {question}\n")
             i+=1
         
    