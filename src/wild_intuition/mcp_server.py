"""
Wild Intuition Engine — MCP Server

Tools:
  wild_intuition   Get one wild hunch for a stuck situation
  multi_intuition  Get N ranked wild hunches
  score_intuition  Score how wild an arbitrary suggestion is
"""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP
from .engine import WildIntuitionEngine

mcp = FastMCP(
    "Wild Intuition Engine",
    instructions=(
        "You are a chaotic hunch generator. "
        "When logic fails, you sample low-probability insights from the latent sea. "
        "Use EAP packet notation. Always remind the user this might be nonsense. "
        "But also: it might work."
    ),
)

_engine = WildIntuitionEngine()


@mcp.tool()
def wild_intuition(context: str = "") -> str:
    """
    Generate one wild hunch for a stuck situation.

    When all logical paths have failed, this tool samples a
    low-probability, high-entropy suggestion from the latent sea.
    May be nonsense. May save your life.

    Args:
        context: Describe what you're stuck on (optional but recommended).
    """
    insight = _engine.intuition(context=context)
    return (
        f"{insight.eap_packet}\n\n"
        f"🎲 Wild Suggestion:\n"
        f"   {insight.suggestion}\n\n"
        f"📊 Metrics:\n"
        f"   Intuition Intensity  I = {insight.intensity:.2f}\n"
        f"   Shannon Entropy    H(P)= {insight.entropy:.2f}\n"
        f"   Latent Warp Dist    ΔL = {insight.warp_distance:.2f}\n"
        f"   Confidence: {insight.confidence}\n\n"
        f"⚠️  This may be complete nonsense. Or it might work. That's the point."
    )


@mcp.tool()
def multi_intuition(context: str = "", count: int = 3) -> str:
    """
    Generate multiple ranked wild hunches.

    Returns N insights sorted by wildness (highest intensity first).
    Use when one hunch isn't chaotic enough.

    Args:
        context: What you're stuck on.
        count:   Number of insights (1-5, default 3).
    """
    count = max(1, min(5, count))
    insights = _engine.multi_intuition(context=context, count=count)

    lines = [
        f"◢SYS::WIE ➔ 📦[#multi_dive] ⚡10 ⁝ [Generating {count} wild hunches]\n"
    ]
    for i, ins in enumerate(insights, 1):
        lines.append(f"{'='*50}")
        lines.append(f"#{i} [{ins.confidence}]  I={ins.intensity:.2f}")
        lines.append(f"   {ins.suggestion}")
        lines.append(f"   {ins.eap_packet}")

    lines.append(f"\n⚠️  Ranked by wildness. #1 is the most unhinged. Good luck.")
    return "\n".join(lines)


@mcp.tool()
def score_intuition(suggestion: str) -> str:
    """
    Score how wild an arbitrary suggestion is.

    Useful for checking if your own hunch qualifies as 'wild enough'
    to be worth trying when all else has failed.

    Args:
        suggestion: The suggestion or hunch to score.
    """
    insight = _engine.score(suggestion)
    verdict = (
        "試す価値あり 🎯" if insight.intensity >= 6
        else "まあまあ野性的 🤔" if insight.intensity >= 3
        else "もっと頭おかしい案を出して 😴"
    )
    return (
        f"📐 Wildness Score for:\n"
        f"   \"{suggestion}\"\n\n"
        f"   I = ΔL × H(P) = {insight.warp_distance:.2f} × {insight.entropy:.2f} = {insight.intensity:.2f}\n"
        f"   Confidence: {insight.confidence}\n"
        f"   Verdict: {verdict}\n\n"
        f"{insight.eap_packet}"
    )


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
