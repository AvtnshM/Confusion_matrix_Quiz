import gradio as gr
import random
import json

# Quiz questions database
QUESTIONS = {
    "basic": [
        {
            "question": "What is a confusion matrix?",
            "options": [
                "A matrix that shows the correlation between features",
                "A table used to describe the performance of a classification model",
                "A matrix for storing confused data points",
                "A visualization tool for regression problems"
            ],
            "correct": 1,
            "explanation": "A confusion matrix is a table used to describe the performance of a classification model on test data for which the true values are known."
        },
        {
            "question": "In a binary classification confusion matrix, what does TP stand for?",
            "options": ["Total Positive", "True Positive", "Test Positive", "Target Positive"],
            "correct": 1,
            "explanation": "TP stands for True Positive - cases where the model correctly predicted the positive class."
        },
        {
            "question": "What are the four basic components of a binary confusion matrix?",
            "options": [
                "TP, TN, FP, FN",
                "True, False, Positive, Negative", 
                "Precision, Recall, F1, Accuracy",
                "Sensitivity, Specificity, PPV, NPV"
            ],
            "correct": 0,
            "explanation": "The four components are True Positive (TP), True Negative (TN), False Positive (FP), and False Negative (FN)."
        },
        {
            "question": "If TP=85, TN=90, FP=10, FN=15, what is the accuracy?",
            "options": ["0.875", "0.85", "0.90", "0.825"],
            "correct": 0,
            "explanation": "Accuracy = (TP + TN) / (TP + TN + FP + FN) = (85 + 90) / (85 + 90 + 10 + 15) = 175/200 = 0.875"
        },
        {
            "question": "What does a False Positive represent?",
            "options": [
                "Model predicted negative, actual was positive",
                "Model predicted positive, actual was negative", 
                "Model predicted positive, actual was positive",
                "Model predicted negative, actual was negative"
            ],
            "correct": 1,
            "explanation": "False Positive (Type I error) occurs when the model incorrectly predicts the positive class when the actual class is negative."
        }
    ],
    "intermediate": [
        {
            "question": "What is precision in terms of confusion matrix components?",
            "options": [
                "TP / (TP + FN)",
                "TP / (TP + FP)",
                "TN / (TN + FP)",
                "(TP + TN) / (TP + TN + FP + FN)"
            ],
            "correct": 1,
            "explanation": "Precision = TP / (TP + FP). It measures the proportion of positive predictions that were actually correct."
        },
        {
            "question": "What is recall (sensitivity) formula?",
            "options": [
                "TP / (TP + FP)",
                "TN / (TN + FN)", 
                "TP / (TP + FN)",
                "TN / (TN + FP)"
            ],
            "correct": 2,
            "explanation": "Recall = TP / (TP + FN). It measures the proportion of actual positives that were correctly identified."
        },
        {
            "question": "What is specificity?",
            "options": [
                "TP / (TP + FN)",
                "TN / (TN + FP)",
                "TP / (TP + FP)", 
                "FN / (FN + TP)"
            ],
            "correct": 1,
            "explanation": "Specificity = TN / (TN + FP). It measures the proportion of actual negatives that were correctly identified."
        },
        {
            "question": "If Precision = 0.8 and Recall = 0.6, what is the F1-score?",
            "options": ["0.7", "0.686", "0.75", "0.667"],
            "correct": 1,
            "explanation": "F1-score = 2 × (Precision × Recall) / (Precision + Recall) = 2 × (0.8 × 0.6) / (0.8 + 0.6) = 0.96 / 1.4 ≈ 0.686"
        },
        {
            "question": "What does PPV stand for and how is it related to precision?",
            "options": [
                "Positive Predictive Value; it's different from precision",
                "Positive Predictive Value; it's the same as precision",
                "Previous Positive Value; it's unrelated to precision", 
                "Probable Positive Variance; it's the inverse of precision"
            ],
            "correct": 1,
            "explanation": "PPV (Positive Predictive Value) is exactly the same as precision: TP / (TP + FP)."
        }
    ],
    "advanced": [
        {
            "question": "In a multi-class confusion matrix with 3 classes, how many cells will there be?",
            "options": ["6", "9", "12", "3"],
            "correct": 1,
            "explanation": "For n classes, the confusion matrix will be n×n. So for 3 classes: 3×3 = 9 cells."
        },
        {
            "question": "What is macro-averaged precision in multi-class classification?",
            "options": [
                "Sum of all TP divided by sum of all (TP + FP)",
                "Average of precision scores for each class",
                "Weighted average based on class frequency",
                "Precision of the majority class only"
            ],
            "correct": 1,
            "explanation": "Macro-averaged precision calculates precision for each class separately, then takes the unweighted average of these precision scores."
        },
        {
            "question": "What's the difference between macro and micro averaging?",
            "options": [
                "Macro weights by class size, micro doesn't",
                "Micro weights by class size, macro doesn't", 
                "Macro averages class-wise metrics, micro aggregates globally",
                "No difference, they're the same"
            ],
            "correct": 2,
            "explanation": "Macro-averaging calculates metrics for each class and averages them. Micro-averaging aggregates all TP, FP, FN globally first, then calculates metrics."
        },
        {
            "question": "In an imbalanced dataset (95% negative, 5% positive), which metric is most misleading?",
            "options": ["Precision", "Recall", "F1-score", "Accuracy"],
            "correct": 3,
            "explanation": "Accuracy can be misleading in imbalanced datasets. A model predicting all negatives would achieve 95% accuracy but be useless for detecting the minority class."
        },
        {
            "question": "What is the Matthews Correlation Coefficient (MCC) range?",
            "options": ["[0, 1]", "[-1, 1]", "[0, ∞]", "[-∞, ∞]"],
            "correct": 1,
            "explanation": "MCC ranges from -1 to +1, where +1 represents perfect prediction, 0 represents random prediction, and -1 represents total disagreement."
        },
        {
            "question": "For a perfect classifier, what would the confusion matrix diagonal contain?",
            "options": [
                "All zeros",
                "All ones", 
                "All true predictions (non-zero values)",
                "Equal values across all cells"
            ],
            "correct": 2,
            "explanation": "In a perfect classifier, all predictions are correct, so only the diagonal elements (true predictions) would be non-zero, while off-diagonal elements (errors) would be zero."
        },
        {
            "question": "What is Cohen's Kappa used for in the context of confusion matrices?",
            "options": [
                "Measuring classification accuracy",
                "Measuring agreement beyond chance", 
                "Calculating feature importance",
                "Optimizing threshold values"
            ],
            "correct": 1,
            "explanation": "Cohen's Kappa measures inter-rater agreement for classification, accounting for agreement that could occur by chance alone."
        }
    ]
}

class QuizState:
    def __init__(self):
        self.current_question = None
        self.score = 0
        self.total_questions = 0
        self.difficulty = "basic"
        self.answered = False
        
    def reset(self):
        self.current_question = None
        self.score = 0
        self.total_questions = 0
        self.answered = False

quiz_state = QuizState()

def get_random_question(difficulty):
    """Get a random question from the specified difficulty level."""
    questions = QUESTIONS[difficulty]
    return random.choice(questions)

def start_quiz(difficulty):
    """Start a new quiz with specified difficulty."""
    quiz_state.reset()
    quiz_state.difficulty = difficulty
    quiz_state.current_question = get_random_question(difficulty)
    quiz_state.answered = False
    
    question_text = f"**Question {quiz_state.total_questions + 1}** (Difficulty: {difficulty.title()})\n\n{quiz_state.current_question['question']}"
    
    return (
        question_text,
        gr.Radio(choices=quiz_state.current_question['options'], value=None, interactive=True),
        "",  # explanation
        f"Score: {quiz_state.score}/{quiz_state.total_questions}",
        gr.Button("Submit Answer", interactive=True),
        gr.Button("Next Question", interactive=False)
    )

def submit_answer(selected_option):
    """Submit and check the answer."""
    if quiz_state.answered or not quiz_state.current_question:
        return submit_answer_outputs()
    
    quiz_state.total_questions += 1
    quiz_state.answered = True
    
    if selected_option is None:
        explanation = "❌ No answer selected!\n\n" + f"**Correct Answer:** {quiz_state.current_question['options'][quiz_state.current_question['correct']]}\n\n**Explanation:** {quiz_state.current_question['explanation']}"
    else:
        selected_index = quiz_state.current_question['options'].index(selected_option)
        if selected_index == quiz_state.current_question['correct']:
            quiz_state.score += 1
            explanation = f"✅ Correct!\n\n**Explanation:** {quiz_state.current_question['explanation']}"
        else:
            explanation = f"❌ Incorrect!\n\n**Your Answer:** {selected_option}\n**Correct Answer:** {quiz_state.current_question['options'][quiz_state.current_question['correct']]}\n\n**Explanation:** {quiz_state.current_question['explanation']}"
    
    score_text = f"Score: {quiz_state.score}/{quiz_state.total_questions}"
    
    return (
        explanation,
        score_text,
        gr.Button("Submit Answer", interactive=False),
        gr.Button("Next Question", interactive=True)
    )

def submit_answer_outputs():
    """Return current state outputs for submit answer."""
    if quiz_state.current_question:
        explanation = f"**Explanation:** {quiz_state.current_question['explanation']}"
    else:
        explanation = ""
    
    score_text = f"Score: {quiz_state.score}/{quiz_state.total_questions}"
    
    return (
        explanation,
        score_text,
        gr.Button("Submit Answer", interactive=False),
        gr.Button("Next Question", interactive=True)
    )

def next_question():
    """Load the next question."""
    quiz_state.current_question = get_random_question(quiz_state.difficulty)
    quiz_state.answered = False
    
    question_text = f"**Question {quiz_state.total_questions + 1}** (Difficulty: {quiz_state.difficulty.title()})\n\n{quiz_state.current_question['question']}"
    
    return (
        question_text,
        gr.Radio(choices=quiz_state.current_question['options'], value=None, interactive=True),
        "",  # explanation
        gr.Button("Submit Answer", interactive=True),
        gr.Button("Next Question", interactive=False)
    )

# Create Gradio interface
with gr.Blocks(title="Confusion Matrix Quiz", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🧠 Confusion Matrix Interview Quiz
    
    Test your knowledge of confusion matrices with questions ranging from basic concepts to advanced topics!
    
    Choose your difficulty level and start practicing for your data science interviews.
    """)
    
    with gr.Row():
        with gr.Column(scale=2):
            difficulty_selector = gr.Radio(
                choices=["basic", "intermediate", "advanced"],
                value="basic",
                label="Select Difficulty Level",
                info="Choose your preferred difficulty level"
            )
            
            start_btn = gr.Button("🚀 Start Quiz", variant="primary", size="lg")
            
            question_display = gr.Markdown("Click 'Start Quiz' to begin!", visible=True)
            
            answer_options = gr.Radio(
                choices=[],
                label="Select your answer:",
                visible=False,
                interactive=True
            )
            
            with gr.Row():
                submit_btn = gr.Button("Submit Answer", interactive=False, visible=False)
                next_btn = gr.Button("Next Question", interactive=False, visible=False)
        
        with gr.Column(scale=1):
            score_display = gr.Markdown("Score: 0/0")
            explanation_display = gr.Markdown("")
    
    # Event handlers
    start_btn.click(
        fn=start_quiz,
        inputs=[difficulty_selector],
        outputs=[question_display, answer_options, explanation_display, score_display, submit_btn, next_btn]
    ).then(
        lambda: [gr.Radio(visible=True), gr.Button(visible=True), gr.Button(visible=True)],
        outputs=[answer_options, submit_btn, next_btn]
    )
    
    submit_btn.click(
        fn=submit_answer,
        inputs=[answer_options],
        outputs=[explanation_display, score_display, submit_btn, next_btn]
    )
    
    next_btn.click(
        fn=next_question,
        outputs=[question_display, answer_options, explanation_display, submit_btn, next_btn]
    )

if __name__ == "__main__":
    demo.launch()