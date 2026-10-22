from agent_framework.orchestrations import AgentRequestInfoResponse


# 1. Define an approval-required tool
async def watch_and_get_feedback(event_stream):
    paused_agents = {}
    async for event in event_stream:

        if event.type == "request_info":
            paused_agents[event.request_id] = event.data

        elif event.type == "output":
            # speaker = event.data.author_name or event.data.role
            print(f"{event.data.text}", end="")

    human_responses = {}
    for request_id, agent_data in paused_agents.items():
        # Show what the paused agent wrote
        print(f"\n Agent '{agent_data.executor_id}' wrote:")
        print(f" {agent_data.agent_response.text}")
        print("\n Type your feedback or Type DONE to accept output.")
        user_input = input("Your feedback: ").strip()
        if user_input.upper() == "DONE":
            human_responses[request_id] = AgentRequestInfoResponse.approve()
        else:
            human_responses[request_id] = AgentRequestInfoResponse.from_strings([user_input])
    return human_responses if human_responses else None