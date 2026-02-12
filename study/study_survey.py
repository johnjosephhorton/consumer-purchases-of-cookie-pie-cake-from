from edsl import Survey, QuestionMultipleChoice

# === CHOICE TASKS ===

q_choice_1 = QuestionMultipleChoice(
    question_name="choice_task_1",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_1_opt_a }}
Option B: {{ task_1_opt_b }}
Option C: {{ task_1_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_2 = QuestionMultipleChoice(
    question_name="choice_task_2",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_2_opt_a }}
Option B: {{ task_2_opt_b }}
Option C: {{ task_2_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_3 = QuestionMultipleChoice(
    question_name="choice_task_3",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_3_opt_a }}
Option B: {{ task_3_opt_b }}
Option C: {{ task_3_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_4 = QuestionMultipleChoice(
    question_name="choice_task_4",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_4_opt_a }}
Option B: {{ task_4_opt_b }}
Option C: {{ task_4_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_5 = QuestionMultipleChoice(
    question_name="choice_task_5",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_5_opt_a }}
Option B: {{ task_5_opt_b }}
Option C: {{ task_5_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_6 = QuestionMultipleChoice(
    question_name="choice_task_6",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_6_opt_a }}
Option B: {{ task_6_opt_b }}
Option C: {{ task_6_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_7 = QuestionMultipleChoice(
    question_name="choice_task_7",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_7_opt_a }}
Option B: {{ task_7_opt_b }}
Option C: {{ task_7_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

q_choice_8 = QuestionMultipleChoice(
    question_name="choice_task_8",
    question_text="""You are shopping at a grocery store and browsing the bakery section. You are looking at cookies. Which of the following cookies would you choose?

Option A: {{ task_8_opt_a }}
Option B: {{ task_8_opt_b }}
Option C: {{ task_8_opt_c }}

Which option would you choose?""",
    question_options=["Option A", "Option B", "Option C"]
)

# === SURVEY ===

survey = Survey([
    q_choice_1, q_choice_2, q_choice_3, q_choice_4,
    q_choice_5, q_choice_6, q_choice_7, q_choice_8
])
