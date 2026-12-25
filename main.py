from kernel.kernel import Kernel
from kernel.agent_router import AgentRouter
from sentence_transformers import SentenceTransformer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

console = Console()


def apply_mode_instruction(query: str, mode: str) -> str:
    if mode == "teach":
        return (
            f"{query}\n\n"
            "Instructions:\n"
            "1. Complete the requested task clearly first (e.g., write the lyrics or the code).\n"
            "2. Immediately after, add a concise 'Step-by-Step Guide' section that teaches the user "
            "how to do it themselves from scratch. Use short bullet points, clear headings, and plain "
            "language. Avoid bloated tables, decorative horizontal rules, or unnecessary checklists."
        )
    return (
        f"{query}\n\n"
        "Instructions:\n"
        "Just complete the task directly and concisely. Do not add tutorials or long explanations."
    )


def main():
    kernel = Kernel()
    kernel.start()

    embedder = SentenceTransformer("all-MiniLM-L6-v2")
    router = AgentRouter(
        kernel.agent_manager,
        default_agent="technical_engineer",
        embedder=embedder,
    )

    mode = "direct"
    print("\nELIRA is ready.")
    print("Modes: 'direct' (just finish the task) | 'teach' (do the task + teach step-by-step)")
    print("Switch anytime with '/mode direct' or '/mode teach'. Type 'exit' to quit.\n")

    chosen = input("Select starting mode [direct/teach] (default: direct) > ").strip().lower()
    if chosen in {"direct", "teach"}:
        mode = chosen
    print(f"Active mode: {mode}\n")

    try:
        while True:
            try:
                query = input(f"You [{mode}] > ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break

            if not query:
                continue

            if query.lower() in {"exit", "quit"}:
                break

            if query.lower().startswith("/mode "):
                new_mode = query.split(maxsplit=1)[1].strip().lower()
                if new_mode in {"direct", "teach"}:
                    mode = new_mode
                    print(f"Switched to mode: {mode}\n")
                else:
                    print("Unknown mode. Use '/mode direct' or '/mode teach'.\n")
                continue

            agent_name, agent = router.route(query)
            wrapped_query = apply_mode_instruction(query, mode)

            console.print(f"\n[bold cyan]{agent_name}[/bold cyan] [dim](mode: {mode})[/dim]")
            response = agent.execute(wrapped_query)
            console.print()
            console.print(Panel(Markdown(response), border_style="cyan", padding=(1, 2)))
            console.print()
    finally:
        kernel.stop()


if __name__ == "__main__":
    main()
