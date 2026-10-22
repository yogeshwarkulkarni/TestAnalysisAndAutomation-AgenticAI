from agent_framework.orchestrations import SequentialBuilder


def build_sequential_workflow(jira_story_analyst_agent, test_scenario_agent, create_detailed_test_case_agent,
                              playwright_test_agent):
    return SequentialBuilder(
        participants=[jira_story_analyst_agent, test_scenario_agent, create_detailed_test_case_agent,
                      playwright_test_agent],
        output_from="all").with_request_info(
        agents=[jira_story_analyst_agent, test_scenario_agent, create_detailed_test_case_agent])
