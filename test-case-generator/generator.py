import os
from typing import List
import json
from openai import OpenAI
from models import TestCase, TestScenario

class TestCaseGenerator:
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY environment variable.")
        self.client = OpenAI()
        
    def generate_test_scenarios(self, user_story: str) -> List[TestScenario]:
        try:
            # First, analyze the user story to identify test scenarios
            scenarios_response = self.client.chat.completions.create(
                model="gpt-3.5-turbo-0125",
                messages=[
                    {"role": "system", "content": """You are a QA expert. Analyze the user story and identify distinct test scenarios. 
                     Format your response as a JSON object with a 'scenarios' array containing objects with 'title' and 'description' fields."""},
                    {"role": "user", "content": f"Generate test scenarios for this user story:\n{user_story}"}
                ],
                response_format={ "type": "json_object" }
            )
            
            scenarios_raw = json.loads(scenarios_response.choices[0].message.content)["scenarios"]
            scenarios = [TestScenario(s['title'], s['description']) for s in scenarios_raw]
            
            # For each scenario, generate detailed test cases
            for scenario in scenarios:
                test_cases_response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo-0125",
                    messages=[
                        {"role": "system", "content": """You are a QA expert. Generate detailed test cases for the given scenario.
                         Each test case should include:
                         - Title
                         - Description
                         - Preconditions (list)
                         - Steps (list)
                         - Expected Results (list)
                         - Priority (High/Medium/Low)
                         - Type (Functional/Integration/Edge Case)
                         Format as JSON object with a 'test_cases' array."""},
                        {"role": "user", "content": f"Generate test cases for scenario: {scenario.title}\n{scenario.description}"}
                    ],
                    response_format={ "type": "json_object" }
                )
                
                test_cases_raw = json.loads(test_cases_response.choices[0].message.content)["test_cases"]
                for tc in test_cases_raw:
                    test_case = TestCase(
                        title=tc['title'],
                        description=tc['description'],
                        preconditions=tc['preconditions'],
                        steps=tc['steps'],
                        expected_results=tc['expected_results'],
                        priority=tc['priority'],
                        type=tc['type']
                    )
                    scenario.add_test_case(test_case)
            
            return scenarios
            
        except Exception as e:
            raise Exception(f"Error generating test scenarios: {str(e)}")

    def format_output(self, scenarios: List[TestScenario], format: str = "text") -> str:
        """Format the test scenarios and cases in the specified format"""
        if format == "text":
            output = []
            for scenario in scenarios:
                output.append(f"\n=== Test Scenario: {scenario.title} ===")
                output.append(f"Description: {scenario.description}\n")
                
                for i, test_case in enumerate(scenario.test_cases, 1):
                    output.append(f"Test Case {i}: {test_case.title}")
                    output.append(f"Description: {test_case.description}")
                    output.append("Preconditions:")
                    for pre in test_case.preconditions:
                        output.append(f"  - {pre}")
                    output.append("\nSteps:")
                    for j, step in enumerate(test_case.steps, 1):
                        output.append(f"  {j}. {step}")
                    output.append("\nExpected Results:")
                    for result in test_case.expected_results:
                        output.append(f"  - {result}")
                    output.append(f"Priority: {test_case.priority}")
                    output.append(f"Type: {test_case.type}\n")
            
            return "\n".join(output)
        else:
            raise ValueError(f"Unsupported output format: {format}")