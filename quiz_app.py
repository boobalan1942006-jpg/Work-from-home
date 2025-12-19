# ==================== STEP 1: IMPORT LIBRARY ====================
# Import Streamlit library for creating web interface
import streamlit as st

# ==================== STEP 2: CREATE QUIZ DATA ====================
# Store all quiz questions with options and correct answers in a list of dictionaries
# Each dictionary represents one question with its options and correct answer
quiz_data = [
    {
        "question": "What is the capital of France?",
        "options": ["London", "Paris", "Berlin", "Madrid"],
        "correct": "Paris"
    },
    {
        "question": "Which programming language is known as the 'language of the web'?",
        "options": ["Python", "Java", "JavaScript", "C++"],
        "correct": "JavaScript"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Computer Processing Unit"],
        "correct": "Central Processing Unit"
    },
    {
        "question": "Who developed the Python programming language?",
        "options": ["James Gosling", "Guido van Rossum", "Dennis Ritchie", "Bjarne Stroustrup"],
        "correct": "Guido van Rossum"
    },
    {
        "question": "What is 2 + 2 * 2?",
        "options": ["8", "6", "4", "10"],
        "correct": "6"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "correct": "Mars"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "correct": "Pacific Ocean"
    },
    {
        "question": "In which year did India gain independence?",
        "options": ["1945", "1947", "1950", "1952"],
        "correct": "1947"
    },
    {
        "question": "What is the smallest prime number?",
        "options": ["0", "1", "2", "3"],
        "correct": "2"
    },
    {
        "question": "Which data structure follows LIFO (Last In First Out)?",
        "options": ["Queue", "Stack", "Array", "Tree"],
        "correct": "Stack"
    }
]

# ==================== STEP 3: INITIALIZE SESSION STATE ====================
# Session state helps remember values even when the page refreshes
# This is crucial for tracking quiz progress across multiple interactions
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0  # Track which question we're on (starts at 0)
    st.session_state.score = 0  # Track how many correct answers (starts at 0)
    st.session_state.answers = []  # Store all user's answers in a list
    st.session_state.quiz_completed = False  # Check if quiz is finished (starts as False)

# ==================== STEP 4: FUNCTION TO DISPLAY QUESTION ====================
def display_question():
    """
    This function displays the current question with its options
    Returns the user's selected answer
    """
    # Get the current question data from quiz_data list
    question_data = quiz_data[st.session_state.current_question]
    
    # Display question number (add 1 because we start counting from 0)
    st.subheader(f"Question {st.session_state.current_question + 1} of {len(quiz_data)}")
    
    # Display the actual question text
    st.write(f"**{question_data['question']}**")
    
    # Display options as radio buttons (user can select only one)
    answer = st.radio(
        "Select your answer:",
        question_data['options'],  # List of 4 options
        key=f"question_{st.session_state.current_question}"  # Unique key for each question
    )
    
    # Return the selected answer
    return answer

# ==================== STEP 5: FUNCTION TO SUBMIT ANSWER ====================
def submit_answer(selected_answer):
    """
    This function processes the submitted answer
    Checks if it's correct, updates score, and moves to next question
    """
    # Get the current question data
    question_data = quiz_data[st.session_state.current_question]
    
    # Check if the selected answer matches the correct answer
    if selected_answer == question_data['correct']:
        st.session_state.score += 1  # Increase score by 1 if correct
    
    # Store the user's answer in the answers list
    st.session_state.answers.append(selected_answer)
    
    # Decide what to do next: move to next question or finish quiz
    if st.session_state.current_question < len(quiz_data) - 1:
        # If more questions remain, move to next question
        st.session_state.current_question += 1
    else:
        # If this was the last question, mark quiz as completed
        st.session_state.quiz_completed = True

def reset_quiz():
    """Reset all session state variables to restart the quiz"""
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.answers = []
    st.session_state.quiz_completed = False

def display_results():
    """Display final score and result (Pass/Fail)"""
    total_questions = len(quiz_data)
    score = st.session_state.score
    percentage = (score / total_questions) * 100
    
    st.balloons()  # Celebration animation
    
    st.header("🎉 Quiz Completed!")
    st.write("---")
    
    # Display score
    st.metric("Your Score", f"{score}/{total_questions}")
    st.progress(percentage / 100)
    st.write(f"**Percentage: {percentage:.1f}%**")
    
    # Determine Pass/Fail (60% passing criteria)
    if percentage >= 60:
        st.success("🎊 Congratulations! You PASSED!")
    else:
        st.error("😔 Sorry, you FAILED. Better luck next time!")
    
    st.write("---")
    
    # Display detailed results
    st.subheader("📊 Detailed Results")
    for i, question_data in enumerate(quiz_data):
        user_answer = st.session_state.answers[i]
        correct_answer = question_data['correct']
        
        with st.expander(f"Question {i+1}: {question_data['question']}"):
            st.write(f"**Your Answer:** {user_answer}")
            st.write(f"**Correct Answer:** {correct_answer}")
            
            if user_answer == correct_answer:
                st.success("✓ Correct")
            else:
                st.error("✗ Incorrect")

# ==================== MAIN APPLICATION ====================

def main():
    """Main function to run the quiz application"""
    
    # Page configuration
    st.set_page_config(
        page_title="Online Quiz System",
        page_icon="📝",
        layout="centered"
    )
    
    # Application header
    st.title("📝 Online Quiz System")
    st.write("Welcome to the quiz! Test your knowledge by answering the following questions.")
    st.write("---")
    
    # Check if quiz is completed
    if not st.session_state.quiz_completed:
        # Display current question
        selected_answer = display_question()
        
        st.write("")  # Add spacing
        
        # Create columns for buttons
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col2:
            # Submit button
            if st.button("Submit Answer ➡️", type="primary", use_container_width=True):
                if selected_answer:
                    submit_answer(selected_answer)
                    st.rerun()  # Refresh page to show next question
        
        # Display progress
        st.write("---")
        progress = (st.session_state.current_question) / len(quiz_data)
        st.progress(progress)
        st.write(f"Progress: {st.session_state.current_question}/{len(quiz_data)} questions answered")
        
    else:
        # Display final results
        display_results()
        
        st.write("---")
        
        # Restart quiz button
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🔄 Restart Quiz", type="primary", use_container_width=True):
                reset_quiz()
                st.rerun()
    
    # Footer
    st.write("---")
    st.caption("💡 Online Quiz System | Built with Python & Streamlit")

# ==================== RUN APPLICATION ====================
if __name__ == "__main__":
    main()