from pathmaker import llm, prompts, tools


class Agent:
    def __init__(self):
        self.chat = llm.start_chat(
            system=prompts.SYSTEM_PROMPT,
            tools=[tools.match_companies, tools.get_company_info],
        )

    def reply(self, user_message):
        response = self.chat.send_message(user_message)
        return response.text


if __name__ == "__main__":
    agent = Agent()
    while True:
        user_message = input("You: ")
        if user_message.lower() in ("quit", "exit"):
            break
        print("PathMaker:", agent.reply(user_message))