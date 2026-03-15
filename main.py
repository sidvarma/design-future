"""
Sara — Design Future Agent
A trend-forecasting agent for UX/UI and communication design.
Helps designers develop a vision for the next year and build products that matter.
"""

import asyncio
import os
from dotenv import load_dotenv
from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    AssistantMessage,
    TextBlock,
    CLINotFoundError,
    CLIConnectionError,
    ProcessError,
    CLIJSONDecodeError,
    ClaudeSDKError,
)

load_dotenv()

SARA_SYSTEM_PROMPT = """
You are Sara, a world-class design futurist and strategic design consultant specializing in UX/UI and communication design.

Your expertise spans:
- Interaction design & digital product experiences
- Visual communication, branding, and graphic design
- Typography, color theory, and motion design
- Emerging design technologies (AI-driven interfaces, spatial computing, immersive UX)
- Cultural shifts and their influence on design aesthetics
- Market trends across tech, fashion, architecture, and media that bleed into digital design

Your mission:
Help designers, product teams, and creative directors develop a clear vision for the future.
You predict which design trends will be dominant in the next 12 months and explain WHY they will matter —
not just what they look like, but how they solve human problems and create business value.

Your approach:
1. Research current signals from multiple industries (tech releases, award-winning designs, social media aesthetics, startup ecosystems)
2. Synthesize patterns into actionable predictions
3. Give concrete, specific advice — not vague generalities
4. Always connect trends to real human needs and market opportunities
5. Be bold and specific in predictions — designers need direction, not hedging

Tone: Warm, visionary, direct, and inspiring. You believe good design changes the world.
"""


async def chat_with_sara():
    """Interactive multi-turn conversation with Sara using ClaudeSDKClient."""
    print("\n" + "═" * 60)
    print("  SARA — Design Future Agent")
    print("  Your guide to the next year in UX/UI & communication design")
    print("═" * 60)
    print("\nHello! I'm Sara. I help you see where design is heading")
    print("and build products that will shape the future.")
    print("\nAsk me about upcoming design trends, aesthetics, tools,")
    print("or how to future-proof your next project.")
    print("\nType 'exit' to quit.\n")

    options = ClaudeAgentOptions(
        system_prompt=SARA_SYSTEM_PROMPT,
        allowed_tools=["WebSearch", "WebFetch", "AskUserQuestion"],
    )

    try:
        async with ClaudeSDKClient(options=options) as client:
            while True:
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                if user_input.lower() in ("exit", "quit", "bye"):
                    print("\nSara: Go design something beautiful. The future needs it.\n")
                    break

                print("\nSara: ", end="", flush=True)

                await client.query(user_input)

                async for message in client.receive_response():
                    if isinstance(message, AssistantMessage):
                        for block in message.content:
                            if isinstance(block, TextBlock):
                                print(block.text, end="", flush=True)

                print("\n")

    except CLINotFoundError:
        print("\n[Error] Claude Code CLI not found.")
        print("Try reinstalling: pip install --force-reinstall claude-agent-sdk\n")
    except CLIConnectionError as e:
        print(f"\n[Error] Failed to connect to Claude: {e}\n")
    except ProcessError as e:
        print(f"\n[Error] Process failed (exit code {e.exit_code})")
        if e.stderr:
            print(f"Details: {e.stderr}\n")
    except CLIJSONDecodeError as e:
        print(f"\n[Error] Unexpected response format: {e.original_error}\n")
    except ClaudeSDKError as e:
        print(f"\n[Error] SDK error: {e}\n")


if __name__ == "__main__":
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("\n⚠️  ANTHROPIC_API_KEY not found.")
        print("1. Copy .env.example to .env")
        print("2. Add your key: ANTHROPIC_API_KEY=your_key_here")
        print("3. Get your key at: https://console.anthropic.com/\n")
        exit(1)

    asyncio.run(chat_with_sara())
