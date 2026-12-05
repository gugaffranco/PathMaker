from pathmaker import llm, prompts, schemas, store, tools


class Agent:
    def __init__(self, conversation_id):
        self.conversation_id = conversation_id
        self.messages = store.load_conversation(conversation_id)
        self.chat = llm.start_chat(system=prompts.SYSTEM_PROMPT, tools=[tools.match_companies, tools.get_company_info], messages=self.messages)
        self.profile = schemas.StudentProfile()

    def reply(self, user_message):
        response = self.chat.send_message(user_message)
        self.messages.append({"role": "user", "text": user_message})
        self.messages.append({"role": "model", "text": response.text})
        store.save_conversation(self.conversation_id, self.messages)
        return response.text

    def update_profile(self, user_message):
        message_with_context = (
            f"Current profile: {self.profile.model_dump_json()}\n"
            f"Student message: {user_message}")
        self.profile = llm.ask(message_with_context, system=prompts.PROFILE_EXTRACTION_PROMPT, schema=schemas.StudentProfile)


if __name__ == "__main__":
    saved = store.list_conversations()
    print("Saved conversations:")
    for number, name in enumerate(saved, start=1):
        print(f"  {number}. {name}")
    choice = input("Type a number to open one, or a new name to start a new one: ")
    if choice.isdigit() and 1 <= int(choice) <= len(saved):
        conversation_id = saved[int(choice) - 1]
    else:
        conversation_id = choice
    agent = Agent(conversation_id)
    for message in agent.messages:
        print(f"{message['role']}: {message['text']}")
    while True:
        user_message = input("You: ")
        if not user_message.strip():
            continue
        if user_message.lower() in ("quit", "exit"):
            break
        agent.update_profile(user_message)
        print("PathMaker:", agent.reply(user_message))



#First run:   load -> [] -> chat starts empty -> you talk -> each reply is saved
#Second run:  load -> old messages -> chat starts WITH them -> you keep talking