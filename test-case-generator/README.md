# Test Case Generator

A Python tool that automatically generates test scenarios and test cases from user stories using OpenAI's GPT model.

## Features

- Converts user stories into structured test scenarios
- Generates detailed test cases for each scenario
- Includes preconditions, steps, and expected results
- Assigns priority and test type
- Supports both direct text input and file input
- Formatted output for easy reading

## Installation

1. Create and activate a virtual environment:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Unix/MacOS:
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your OpenAI API key:
Create a `.env` file in the project root and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

### Command Line Interface

1. Generate test cases from a user story text:
```bash
python main.py --story "As a user, I want to reset my password so that I can regain access to my account if I forget it."
```

2. Generate test cases from a file containing a user story:
```bash
python main.py --file user_story.txt
```

### Example User Story
```
As a user,
I want to reset my password
So that I can regain access to my account if I forget it
```

### Example Output
```
=== Test Scenario: Password Reset Flow ===
Description: Verify the complete password reset process

Test Case 1: Successful Password Reset
Description: Verify that a user can successfully reset their password
Preconditions:
  - User has an existing account
  - User is logged out
Steps:
  1. Navigate to login page
  2. Click on "Forgot Password" link
  3. Enter registered email address
  4. Click "Send Reset Link" button
  5. Open email and click reset link
  6. Enter new password
  7. Confirm new password
  8. Submit form
Expected Results:
  - Reset link is sent to email
  - Password is successfully updated
  - User can log in with new password
Priority: High
Type: Functional

[Additional test cases...]
```

## Project Structure

- `main.py`: Entry point and CLI interface
- `generator.py`: Core test case generation logic
- `models.py`: Data models for test scenarios and cases
- `requirements.txt`: Project dependencies

## Assessment Criteria

1. Technical (40%)
   - Uses OpenAI API effectively
   - Proper error handling
   - Clear separation of concerns

2. Usefulness (30%)
   - Saves QA time in test case creation
   - Generates comprehensive test coverage
   - Adaptable to different types of user stories

3. Code Quality (20%)
   - Modular design
   - Clean code structure
   - Type hints and documentation

4. Documentation (10%)
   - Clear installation instructions
   - Usage examples
   - Code comments