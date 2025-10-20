from dataclasses import dataclass
from typing import List

@dataclass
class TestCase:
    title: str
    description: str
    preconditions: List[str]
    steps: List[str]
    expected_results: List[str]
    priority: str
    type: str  # e.g., "Functional", "Integration", "Edge Case"

class TestScenario:
    def __init__(self, title: str, description: str):
        self.title = title
        self.description = description
        self.test_cases: List[TestCase] = []

    def add_test_case(self, test_case: TestCase):
        self.test_cases.append(test_case)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "test_cases": [
                {
                    "title": tc.title,
                    "description": tc.description,
                    "preconditions": tc.preconditions,
                    "steps": tc.steps,
                    "expected_results": tc.expected_results,
                    "priority": tc.priority,
                    "type": tc.type
                }
                for tc in self.test_cases
            ]
        }