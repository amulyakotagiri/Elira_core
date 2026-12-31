import sys
sys.path.insert(0, r"C:\Users\amuly\Downloads\Elira_core")


from kernel.kernel import Kernel
from kernel.agent_router import AgentRouter

k = Kernel()
k.start()
embedder = k.memory.embedder
router = AgentRouter(k.agent_manager, embedder=embedder)

print("=== 1. REGISTERED AGENTS ===")
expected = [
    "technical_engineer",
    "creative_director",
    "personal_agent",
    "personal_finance_agent",
    "corporate_finance_agent",
    "strategy_agent",
    "marketing_agent",
    "sales_agent",
]
for name in expected:
    agent = k.agent_manager.get(name)
    print(f"  [{'OK' if agent else 'MISSING'}] {name}")

print("\n=== 2. ROUTER ACCURACY CHECK (HYBRID: KEYWORD + SEMANTIC) ===")
test_prompts = [
    ("Should we focus on getting our first 3 pilot clients or building more features?", "strategy_agent"),
    ("Create a zero-budget LinkedIn launch campaign for InvoiceAI.", "marketing_agent"),
    ("Write a cold DM and objection handling script to close a pilot deal.", "sales_agent"),
    ("How much did I spend on groceries and personal rent this month?", "personal_finance_agent"),
    ("Show me our company revenue, expenses, and net profit this month.", "corporate_finance_agent"),
    ("I forgot the term for how fast a company runs out of money before it goes broke", "corporate_finance_agent"),
    ("How do I make people notice my new app without paying for ads?", "marketing_agent"),
]

passed = 0
for prompt, target in test_prompts:
    routed, _ = router.route(prompt)
    ok = routed == target
    if ok:
        passed += 1
    print(f"  [{'PASS' if ok else 'FAIL'}] expected={target} | got={routed} | prompt='{prompt[:48]}...'")
print(f"Router score: {passed}/{len(test_prompts)}")
