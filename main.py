from kernel.kernel import Kernel


def main():
    kernel = Kernel()

    kernel.start()

    engineer = kernel.agent_manager.get(
    "technical_engineer"
    )

    response = engineer.execute(
    "Write a Python function that checks if a number is prime."
    )
    print(response)

    kernel.workspace_manager.create("Startup")
    kernel.workspace_manager.create("Personal")

    kernel.workspace_manager.start("Startup")
    kernel.workspace_manager.start("Personal")

    kernel.workspace_manager.focus("Startup")

    print(kernel.workspace_manager.focused_workspace().info())

    print(kernel.info())

    kernel.stop()


if __name__ == "__main__":
    main()