import boto3, json

bedrock_client = boto3.client('bedrock-agent')

agent = bedrock_client.create_agent(
	name='FoofooAI',
	description='Prompt improver powered by Claude',
)

agent_id = agent['agentId']

action_group_response = bedrock_client.create_agent_action_group(
	agentId=agent_id,
	actionGroupName="InvoqueClaudeModel",
	description="Uses Claude for prompt improver",
	functionScema=json.dumps({
		"parameters": {
			"type": "object",
			"properties": {
				"prompt": {"type": "string"}
			},
			"required": ["prompt"]
		}
	}),
)

action_group_id = action_group_response['actionGroupId']

print(f"Action Group Created with ID: {action_group_id}")

