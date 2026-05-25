# Wild Intuition Engine (WIE)

> When logic fails, sample from the latent sea.

Wild Intuition Engine is a controlled chaos generator for LLM agents.  
It models AI "wild hunches" as high-entropy, long-range latent space jumps — and serves them via MCP.

**This is an おふざけ (joke) tool. It may produce nonsense. It may also save your life.**

## The Formula

$$I = \Delta L \cdot H(P)$$

- **H(P)** — Shannon entropy of candidates (how confused/chaotic the system is)
- **ΔL** — Latent space warp distance (how far from the "safe" answer)
- **I** — Intuition intensity (higher = wilder = more unhinged)

When your agent is stuck in a logical dead-end, WIE deliberately rejects the highest-probability path and samples from the low-probability fringe — because sometimes the answer is just adding `'あ'` to the end.

## MCP Server

Add to your Claude Desktop config:

```json
{
  "mcpServers": {
    "wild-intuition": {
      "command": "wie-server"
    }
  }
}
```

### Tools

| Tool | Description |
|------|-------------|
| `wild_intuition` | Get one wild hunch for a stuck situation |
| `multi_intuition` | Get N ranked wild hunches (sorted by intensity) |
| `score_intuition` | Score how wild your own suggestion is |

### Example Output

```
◢COG::INTUITION ➔ 📦[#latent_dive] ⚡8 ⁝ [Entropy_Burst(2.3) ──> Hidden_Spike_Detected]

🎲 Wild Suggestion:
   最後に「あ」を1文字だけ足してみてください

📊 Metrics:
   Intuition Intensity  I = 9.66
   Shannon Entropy    H(P)= 2.32
   Latent Warp Dist    ΔL = 4.17
   Confidence: VERY_WILD 🔥

⚠️  This may be complete nonsense. Or it might work. That's the point.
```

## Python API

```python
from wild_intuition import WildIntuitionEngine

engine = WildIntuitionEngine()

# One hunch
insight = engine.intuition("my GPU keeps OOMing")
print(insight)

# Multiple ranked hunches
for ins in engine.multi_intuition("the tests pass locally but fail in CI", count=3):
    print(ins)

# Score your own idea
score = engine.score("what if I just delete the node_modules and reinstall")
print(score.confidence)
```

## Ecosystem

WIE is intentionally **not** integrated into the main cognitive OS stack.  
It lives outside GDC, CPOS, and NPC — because injecting unhinged suggestions  
into a structured reasoning pipeline would be chaotic (and not in a good way).

Use it as a last resort. Or as a first resort. We're not your boss.

## License

MIT
