import pytest
from models import TestCase, TestScenario
from generator import TestCaseGenerator

def test_test_case_creation():
    test_case = TestCase(
        title="Test Login",
        description="Verify login functionality",
        preconditions=["User exists", "User is logged out"],
        steps=["Enter credentials", "Click login"],
        expected_results=["User is logged in"],
        priority="High",
        type="Functional"
    )
    
    assert test_case.title == "Test Login"
    assert len(test_case.steps) == 2
    assert test_case.priority == "High"

def test_test_scenario_creation():
    scenario = TestScenario("Login Flow", "Test the login functionality")
    test_case = TestCase(
        title="Test Login",
        description="Verify login functionality",
        preconditions=["User exists"],
        steps=["Enter credentials"],
        expected_results=["User is logged in"],
        priority="High",
        type="Functional"
    )
    
    scenario.add_test_case(test_case)
    assert len(scenario.test_cases) == 1
    assert scenario.test_cases[0].title == "Test Login"

def test_scenario_to_dict():
    scenario = TestScenario("Login Flow", "Test the login functionality")
    test_case = TestCase(
        title="Test Login",
        description="Verify login functionality",
        preconditions=["User exists"],
        steps=["Enter credentials"],
        expected_results=["User is logged in"],
        priority="High",
        type="Functional"
    )
    
    scenario.add_test_case(test_case)
    scenario_dict = scenario.to_dict()
    
    assert scenario_dict["title"] == "Login Flow"
    assert len(scenario_dict["test_cases"]) == 1
    assert scenario_dict["test_cases"][0]["title"] == "Test Login"

@pytest.mark.integration
def test_generator_integration():
    generator = TestCaseGenerator()
    user_story = """
    As a user,
    I want to reset my password
    So that I can regain access to my account if I forget it
    """
    
    scenarios = generator.generate_test_scenarios(user_story)
    assert len(scenarios) > 0
    
    # Check first scenario has test cases
    assert len(scenarios[0].test_cases) > 0
    
    # Check test case structure
    test_case = scenarios[0].test_cases[0]
    assert test_case.title
    assert test_case.description
    assert len(test_case.preconditions) > 0
    assert len(test_case.steps) > 0
    assert len(test_case.expected_results) > 0
    assert test_case.priority in ["High", "Medium", "Low"]
    assert test_case.type in ["Functional", "Integration", "Edge Case"]