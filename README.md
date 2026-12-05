Elira_core

A modular AI agent platform written in Python **from scratch, without LangChain or any agent framework**. Elira_core implements its own kernel, agent framework, tool system, model registry and LLM provider layer, so every part of how an agent runs is visible in the code.

Why I built it

I wanted a system of agents to manage all my workflow instead of me having to keep track of everything manually. I also wanted to 
learn to build an operating system so I tried to build this completely from scratch                                                                                                                 

Architecture


foundation/   core building blocks (Kernel Foundation v1.0)
kernel/       kernel that runs and coordinates the system
agents/       agent framework and agent manager
tools/        tool manager and tool definitions
memory/       agent memory
messaging/    communication between components
models/       model registry and availability checks
providers/    LLM providers (Ollama)
services/     <what lives here>
storage/      persistence
workflows/    <what lives here>
workspace/    <what lives here>
config/       configuration

Key features

- Agent framework with an agent manager
- Tool manager so agents can call tools
- Model registry with availability checks
- Provider layer, with a **Technical Engineer** agent connected to local LLMs through **Ollama**
- <anything else that works>

Getting started

bash
git clone https://github.com/amulyakotagiri/Elira_core.git
cd Elira_core
pip install -r requirements.txt   # if present
<command you use to run it>


Requirements: Python <version>, [Ollama](https://ollama.com) installed, model `<model name>` pulled.


## Contributors

- [@amulyakotagiri](https://github.com/amulyakotagiri): <what you built>
- [@mallishivakrishna-maker](https://github.com/mallishivakrishna-maker): <what they built>

Status and roadmap

- Done: kernel foundation, agent framework and manager, tool manager, model registry, Ollama provider
- Next: <for example more agents, automated tests, evaluation>
