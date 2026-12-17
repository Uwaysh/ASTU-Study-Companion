
import asyncio
from src.study_agent import create_study_agent


def show_welcome():
    print("\n" + "=" * 55)
    print("             ASTU STUDY COMPANION")
    print("                 AI STUDY AGENT")
    print("=" * 55)

    print("\n  Your personal AI-powered academic assistant.")
    print("  Ask questions using your ASTU lecture materials.")

    print("\n" + "-" * 55)
    print("  AVAILABLE FEATURES")
    print("-" * 55)
    print("  [1] Ask questions about ASTU lecture notes")
    print("  [2] Get simple academic explanations")
    print("  [3] Ask follow-up questions")
    print("  [4] Check saved study progress")
    print("-" * 55)


async def main():
    show_welcome()

    try:
        print("\nLoading AI model and ASTU knowledge base...")

        agent, agent_context = create_study_agent()

        print("\n" + "=" * 55)
        print("  STATUS: ASTU KNOWLEDGE BASE READY")
        print("  STATUS: AI STUDY AGENT READY")
        print("=" * 55)
        print("\n  Type your question below.")
        print("  Type 'exit' to close the application.")

        while True:
            question = input("\nYou: ").strip()

            if question.lower() in ("exit", "quit"):
                print("\nThank you for using ASTU Study Companion!")
                print("Goodbye!\n")
                break

            if not question:
                continue

            try:
                response = await agent.run(
                    user_msg=question,
                    ctx=agent_context,
                    max_iterations=10,
                )

                print("\n" + "-" * 55)
                print("ASTU STUDY AGENT")
                print("-" * 55)
                print(str(response))
                print("-" * 55)

            except Exception as error:
                print("\nAgent error:", error)
                print("Please check that Ollama is running.")

    except Exception as error:
        print("\nCould not start the agent:", error)


if __name__ == "__main__":
    asyncio.run(main())
