from pathlib import Path

BLOCK = r"""
<!-- ELIRA-CLOUD-FIX -->
<style>
  html body #bot-cloud-reply {
    position: absolute !important;
    width: max-content !important;
    min-width: 0 !important;
    max-width: min(420px, 80vw) !important;
    max-height: none !important;
    overflow: visible !important;
    padding: 14px 20px !important;
    border-radius: 30px !important;
    text-align: left !important;
    box-shadow: 0 14px 34px rgba(124,58,237,.22), inset 0 -6px 14px rgba(216,180,254,.25) !important;
  }
  html body #bot-cloud-reply #cloud-reply-text { max-height: 45vh; overflow-y: auto; }
  #bot-cloud-reply .cloud-sender { gap: 16px; }
  html body #bot-cloud-reply::before {
    content: ""; position: absolute; z-index: -1; top: -14px; bottom: auto; left: 28px;
    width: 44px; height: 44px; border-radius: 50%; background: #fff; box-shadow: 30px 4px 0 -6px #fff;
  }
  html body #bot-cloud-reply::after {
    content: ""; position: absolute; top: 50%; bottom: auto; left: -14px;
    width: 14px; height: 14px; border-radius: 50%; background: #fff;
    box-shadow: 0 3px 8px rgba(124,58,237,.2);
  }
  html body #bot-cloud-reply.on-left::after { left: auto; right: -14px; }
</style>
<script>
(function () {
  const BOT_ID = {
    technical_engineer: "tech_agent",
    creative_director: "creative_agent",
    corporate_finance_agent: "finance_agent",
    chief_orchestrator: "orchestrator",
    system: "orchestrator"
  };
  const cloud = document.getElementById("bot-cloud-reply");
  let bot = null, frame = 0;

  function follow() {
    if (!bot || cloud.style.display === "none") return;
    const r = bot.getBoundingClientRect();
    const w = cloud.offsetWidth, h = cloud.offsetHeight, gap = 24;
    const onLeft = r.right + gap + w > window.innerWidth;
    let x = onLeft ? r.left - gap - w : r.right + gap;
    let y = r.top + r.height / 2 - h / 2;
    x = Math.max(12, Math.min(x, window.innerWidth - w - 12));
    y = Math.max(70, Math.min(y, window.innerHeight - h - 150));
    cloud.classList.toggle("on-left", onLeft);
    cloud.style.left = x + window.scrollX + "px";
    cloud.style.top = y + window.scrollY + "px";
    frame = requestAnimationFrame(follow);
  }

  window.showResponse = function (title, steps) {
    if (!steps.length) return;
    const last = steps[steps.length - 1].agent_name;
    setTimeout(() => {
      bot = document.querySelector(`.bot-sprite[data-agent="${BOT_ID[last] || last}"]`)
         || document.querySelector('.bot-sprite[data-agent="orchestrator"]');
      document.getElementById("cloud-sender-name").textContent = friendlyName(last);
      document.getElementById("cloud-reply-text").innerHTML = steps.map(s =>
        (steps.length > 1 ? `<strong>${friendlyName(s.agent_name)}</strong>` : "") +
        `<div class="markdown-body">${marked.parse(s.output || "")}</div>`
      ).join("");
      document.getElementById("responsePanel").classList.remove("open");
      cloud.style.display = "block";
      cancelAnimationFrame(frame);
      follow();
    }, 0);
  };
  console.log("ELIRA cloud fix loaded");
})();
</script>
"""

path = Path("ui/index.html")
if not path.exists():
    raise SystemExit("ui/index.html not found. Run this from the Elira_core folder.")

html = path.read_text(encoding="utf-8-sig")
# drop an earlier copy added by this script
html = html.split("\n<!-- ELIRA-CLOUD-FIX -->")[0] if "ELIRA-CLOUD-FIX" in html else html.rsplit("</body>", 1)[0]
path.write_text(html.rstrip() + "\n" + BLOCK + "</body>\n</html>\n", encoding="utf-8")
print("Updated", path.resolve())