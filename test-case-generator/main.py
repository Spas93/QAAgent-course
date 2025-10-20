import os
import argparse
from dotenv import load_dotenv
from generator import TestCaseGenerator

def main():
    # Load environment variables
    load_dotenv()
    
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Generate test cases from a user story')
    parser.add_argument('--story', '-s', type=str, help='User story text', required=False)
    parser.add_argument('--file', '-f', type=str, help='File containing user story', required=False)
    parser.add_argument('--output', '-o', type=str, help='Output format (text)', default='text')
    
    args = parser.parse_args()
    
    # Validate input
    if not args.story and not args.file:
        parser.error("Either --story or --file must be provided")
    
    if args.story and args.file:
        parser.error("Only one of --story or --file can be provided")
    
    # Get user story
    user_story = ""
    if args.file:
        try:
            with open(args.file, 'r') as f:
                user_story = f.read()
        except Exception as e:
            print(f"Error reading file: {str(e)}")
            return
    else:
        user_story = args.story
    
    # Generate test cases
    try:
        generator = TestCaseGenerator()
        scenarios = generator.generate_test_scenarios(user_story)
        output = generator.format_output(scenarios, args.output)
        print(output)
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()