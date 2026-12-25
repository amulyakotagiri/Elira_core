import re
import time
from pathlib import Path

from kernel.kernel import Kernel
from kernel.agent_router import AgentRouter


# ==========================================
# 1. ROUTING EVALUATION (No LLM calls)
# ==========================================
def eval_router():
    print("\n=== 1. Evaluating AgentRouter ===")

    class DummyManager:
        def get(self, name):
            return name

    router = AgentRouter(DummyManager(), default_agent="technical_engineer")

    golden_set = [
        ("Write a Python function that checks if a number is prime.", "technical_engineer"),
        ("Debug this SQL query that returns duplicate rows.", "technical_engineer"),
        ("How do I fix a Docker container networking error?", "technical_engineer"),
        ("Outline a moody sci-fi opening scene about a lone archivist.", "creative_director"),
        ("Draft a dialogue scene between two rival detectives.", "creative_director"),
        ("Give me a backstory for a rogue AI character.", "creative_director"),
    ]

    passed = 0
    for query, expected in golden_set:
        actual, _ = router.route(query)
        ok = actual == expected
        passed += int(ok)
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] expected={expected:18} actual={actual:18} | {query}")

    print(f"Router Score: {passed}/{len(golden_set)} ({passed / len(golden_set) * 100:.0f}%)")
    return passed, len(golden_set)


# ==========================================
# 2. TECHNICAL ENGINEER EVALUATION
# ==========================================
def eval_technical_engineer(kernel):
    print("\n=== 2. Evaluating technical_engineer ===")
    query = "Write a Python function named is_prime(n) that checks if a number is prime and briefly explain how it works."
    agent = kernel.agent_manager.get("technical_engineer")

    t0 = time.time()
    output = agent.execute(query)
    latency = time.time() - t0

    checks = []

    # Check 1: Extract and execute Python code block
    match = re.search(r"`python\s*(.*?)`", output, re.DOTALL)
    if match:
        code = match.group(1)
        ns = {}
        try:
            exec(code, ns)
            fn = ns.get("is_prime")
            tests = [(-1, False), (0, False), (1, False), (2, True), (3, True), (4, False), (17, True), (25, False)]
            all_ok = callable(fn) and all(fn(x) == exp for x, exp in tests)
            checks.append(("Code unit tests", all_ok, "All 8 assertions passed" if all_ok else "Failed one or more assertions"))
        except Exception as e:
            checks.append(("Code unit tests", False, f"Execution error: {e}"))
    else:
        checks.append(("Code unit tests", False, "No `python code block found"))

    # Check 2: Regression check for the 4k±1 hallucination
    bad_claim = bool(re.search(r"4k\s*[+\-±]|steps of 4", output, re.IGNORECASE))
    checks.append(("No 4k±1 hallucination", not bad_claim, "Clean" if not bad_claim else "Found incorrect '4k±1 / steps of 4' claim"))

    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"  Latency: {latency:.2f}s")
    return sum(ok for _, ok, _ in checks), len(checks)


# ==========================================
# 3. CREATIVE DIRECTOR EVALUATION
# ==========================================
def eval_creative_director(kernel):
    print("\n=== 3. Evaluating creative_director ===")
    query = "Outline a moody sci-fi opening scene about a lone archivist discovering a lost memory vault."
    agent = kernel.agent_manager.get("creative_director")

    t0 = time.time()
    output = agent.execute(query)
    latency = time.time() - t0

    checks = []
    word_count = len(output.split())
    checks.append(("Non-empty response", word_count >= 50, f"{word_count} words returned"))

    export_dir = Path("output/manuscript")
    for ext in ("md", "txt", "docx", "pdf"):
        p = export_dir / f"manuscript.{ext}"
        exists = p.exists() and p.stat().st_size > 0
        size = p.stat().st_size if p.exists() else 0
        checks.append((f"Export manuscript.{ext}", exists, f"{size} bytes"))

    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"  Latency: {latency:.2f}s")
    return sum(ok for _, ok, _ in checks), len(checks)


def main():
    r_pass, r_total = eval_router()

    kernel = Kernel()
    kernel.start()
    try:
        t_pass, t_total = eval_technical_engineer(kernel)
        c_pass, c_total = eval_creative_director(kernel)
    finally:
        kernel.stop()

    total_pass = r_pass + t_pass + c_pass
    total_tests = r_total + t_total + c_total
    print(f"\n=== SUMMARY: {total_pass}/{total_tests} checks passed ===")


if __name__ == "__main__":
    main()
