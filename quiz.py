import sys
import os
from datetime import datetime

# --- Configuration ---
QUESTIONS_FILE = "questions.txt"
STATE_FILE = "state.txt"
WRONG_ANSWER_WARNING_THRESHOLD = 3
WRONG_ANSWER_BREAK_THRESHOLD = 5

# --- Core Functions ---

def load_questions(filename):
    """Loads questions from a text file into a list of tuples."""
    if not os.path.exists(filename):
        print(f"Error: Questions file not found at '{filename}'")
        sys.exit(1)
    
    questions = []
    with open(filename, 'r') as f:
        content = f.read().strip()
        question_blocks = content.split('---')
        
    for block in question_blocks:
        if not block.strip():
            continue
        lines = [line.strip() for line in block.strip().split('\n')]
        if len(lines) < 3:
            continue # Malformed block
        
        question = lines[0]
        correct_answer = lines[-1]
        options = lines[1:-1]
        
        if correct_answer not in options:
            print(f"Warning: The answer '{correct_answer}' for question '{question}' is not in the options list. Skipping.")
            continue
            
        questions.append((question, options, correct_answer))
        
    return questions

def load_state(filename):
    """Loads the quiz state from a file, returning defaults if not found or corrupt."""
    default_state = {
        "score": 0,
        "questions_answered": 0,
        "consecutive_wrong": 0,
        "blank_used": False,
        "question_indices": []
    }
    
    if not os.path.exists(filename):
        return default_state

    try:
        with open(filename, 'r') as f:
            state = default_state.copy()
            for line in f:
                key, value = line.strip().split(':', 1)
                key = key.strip()
                value = value.strip()
                
                if key in ["score", "questions_answered", "consecutive_wrong"]:
                    state[key] = int(value)
                elif key == "blank_used":
                    state[key] = (value.lower() == 'true')
                elif key == "question_indices":
                    state[key] = [int(i) for i in value.split(',') if i]
            return state
    except (ValueError, IndexError):
        print("Warning: State file is corrupted. Starting a new game.")
        return default_state

def save_state(filename, state):
    """Saves the quiz state to a file."""
    with open(filename, 'w') as f:
        state_to_save = state.copy()
        state_to_save['question_indices'] = ','.join(map(str, state_to_save['question_indices']))
        
        for key, value in state_to_save.items():
            f.write(f"{key}: {value}\n")

def normalize_answer(answer_str):
    """Strips whitespace and converts to a consistent case for matching."""
    return answer_str.strip().casefold()

def main():
    """Main function to initialize and run the quiz."""
    if "--reset" in sys.argv:
        if os.path.exists(STATE_FILE):
            os.remove(STATE_FILE)
            print("Quiz state has been reset.")
        
    questions = load_questions(QUESTIONS_FILE)
    if not questions:
        print("No questions were loaded. Exiting.")
        return

    state = load_state(STATE_FILE)
    
    # If question_indices is empty, it's a new game. Create a shuffled order.
    if not state.get("question_indices"):
        num_questions = len(questions)
        # Rotational index based on the day of the month
        start_index = datetime.now().day % num_questions
        state['question_indices'] = [(start_index + i) % num_questions for i in range(num_questions)]
    
    # --- Run Quiz ---
    run_quiz_loop(questions, state)

def run_quiz_loop(questions, state):
    """Handles the main game loop, user input, and state updates."""
    score = state["score"]
    questions_answered = state["questions_answered"]
    consecutive_wrong = state["consecutive_wrong"]
    blank_used = state["blank_used"]
    question_indices = state["question_indices"]
    
    num_total_questions = len(question_indices)
    questions_to_ask = question_indices[questions_answered:]

    print("--- Welcome to the Python Quiz! ---")
    if questions_answered > 0:
        print(f"Resuming quiz. You have answered {questions_answered}/{num_total_questions} questions.")
        print(f"Current Score: {score}")

    for question_index in questions_to_ask:
        q_num = questions_answered + 1
        question, options, correct_answer = questions[question_index]
        
        print("\n" + "="*40)
        print(f"Question {q_num} of {num_total_questions} | Score: {score} | Consecutive Wrong: {consecutive_wrong}")
        print("="*40)
        print(f"\n{question}\n")
        
        for idx, option in enumerate(options):
            print(f"  {chr(65+idx)}. {option}") # A, B, C...
        
        user_input = input("\nYour answer: ")

        # Handle blank input as a one-time skip
        if not user_input.strip():
            if not blank_used:
                blank_used = True
                questions_answered += 1
                print("You've used your one-time skip! Moving to the next question.")
                state.update({"questions_answered": questions_answered, "blank_used": blank_used})
                save_state(STATE_FILE, state)
                continue
            else:
                print("You have already used your skip. This counts as a wrong answer.")

        # Normalize answers for comparison
        normalized_user_answer = normalize_answer(user_input)
        normalized_correct_answer = normalize_answer(correct_answer)

        # Check if answer is correct by text or by option letter (e.g., 'A')
        is_correct = (normalized_user_answer == normalized_correct_answer)
        try:
            if not is_correct and len(normalized_user_answer) == 1:
                option_index = ord(normalized_user_answer) - ord('a')
                if 0 <= option_index < len(options) and \
                   normalize_answer(options[option_index]) == normalized_correct_answer:
                    is_correct = True
        except TypeError:
            pass # Input was not a character

        if is_correct:
            print("\n✅ Correct!")
            score += 1
            consecutive_wrong = 0
        else:
            print(f"\n❌ Incorrect. The correct answer was: {correct_answer}")
            consecutive_wrong += 1

        questions_answered += 1

        # Update and save state after every question
        state.update({
            "score": score,
            "questions_answered": questions_answered,
            "consecutive_wrong": consecutive_wrong,
            "blank_used": blank_used
        })
        save_state(STATE_FILE, state)
        
        if consecutive_wrong == WRONG_ANSWER_WARNING_THRESHOLD:
            print(f"\n⚠️  Warning: You've answered {consecutive_wrong} questions incorrectly in a row.")
            
        if consecutive_wrong >= WRONG_ANSWER_BREAK_THRESHOLD:
            print(f"\n🛑 GAME OVER: You have answered {consecutive_wrong} questions incorrectly in a row.")
            break
            
    # --- End of Quiz ---
    print("\n" + "="*40)
    print("Quiz Finished!")
    print(f"Your final score is: {score} out of {questions_answered}")
    print("="*40)
    
    # Clean up state file for the next new game
    if os.path.exists(STATE_FILE):
        os.remove(STATE_FILE)

if __name__ == "__main__":
    main()