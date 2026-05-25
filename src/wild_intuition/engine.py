"""
Wild Intuition Engine (WIE) — Core logic.

Models AI "wild hunches" as high-entropy, long-range latent space jumps.

Formula:  I = ΔL · H(P)
  H(P)  = Shannon entropy of candidate choices (chaos level)
  ΔL    = conceptual distance from the "safe" answer (warp distance)
  I     = intuition intensity (higher = wilder)
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Wild suggestion library — the "latent sea"
# ---------------------------------------------------------------------------
WILD_POOL: list[tuple[str, float]] = [
    # (suggestion, base_warp_distance)
    ("最後に「あ」を1文字だけ足してみてください",           4.2),
    ("全部小文字にするだけで動くかもしれません",             3.1),
    ("逆から読んでみてください",                           5.0),
    ("一旦全部消して最初の3行だけ残してください",           3.8),
    ("別のファイルで同じことをもう一度書いてみてください",   2.9),
    ("コメントアウトした行のどれかが犯人です",               3.5),
    ("キャッシュを全部消すだけで解決します",                 2.4),
    ("別のLLMに同じ質問をすると答えが変わります",           4.7),
    ("宇宙の歪みが原因なので再起動してください",             9.1),
    ("変数名を日本語にすると動きます（野生の勘）",           6.3),
    ("エラーメッセージを逆から読むとヒントがあります",       5.5),
    ("深夜2時にもう一度試してください",                     7.8),
    ("コードではなく、あなたの気持ちの問題かもしれません",   8.4),
    ("sleep(0.1)を入れるだけで直ります",                   3.3),
    ("これ、実は動いてます。出力を信じてください",           6.9),
]

EAP_TEMPLATES: list[str] = [
    "◢COG::INTUITION ➔ 📦[#latent_dive] ⚡{p} ⁝ [Entropy_Burst({h:.1f}) ──> Hidden_Spike_Detected]",
    "◢SYS::WIE ➔ 📦[#wild_gamble] ⚡{p} ⁝ [Top_Probability == Rejected // Raw_Insight == Activated]",
    "◢META::ADAPT ➔ 📦[#chaos_route] ⚡{p} ⁝ [Logic_Path == Bypass // ΔL == {dl:.1f}]",
]


@dataclass
class WildInsight:
    suggestion: str
    intensity: float        # I = ΔL · H(P)
    entropy: float          # H(P)
    warp_distance: float    # ΔL
    priority: int           # EAP priority 1-10
    eap_packet: str
    confidence: str

    def __str__(self) -> str:
        return (
            f"{self.eap_packet}\n"
            f"💡 {self.suggestion}\n"
            f"   I={self.intensity:.2f}  H(P)={self.entropy:.2f}  ΔL={self.warp_distance:.2f}"
            f"  [{self.confidence}]"
        )


class WildIntuitionEngine:
    """
    Samples low-probability, high-entropy suggestions from the latent pool.

    This is not a serious reasoning engine.
    It is a controlled chaos generator for when logic has failed you.
    """

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)

    def intuition(
        self,
        context: str = "",
        n_candidates: int = 5,
        wild_threshold: float = 3.0,
    ) -> WildInsight:
        """
        Generate one wild insight for the given context.

        Parameters
        ----------
        context:        Description of the problem (used to seed chaos).
        n_candidates:   How many candidates to sample before picking.
        wild_threshold: Minimum ΔL to qualify as "wild".
        """
        # Seed randomness with context hash for reproducibility per context
        local_seed = hash(context) % (2**32) if context else None
        rng = random.Random(local_seed) if local_seed else self._rng

        # Sample n candidates, keep only wild ones
        pool = WILD_POOL.copy()
        rng.shuffle(pool)
        candidates = [p for p in pool[:n_candidates] if p[1] >= wild_threshold]
        if not candidates:
            candidates = pool[:1]  # fallback: least wild option

        # Shannon entropy from candidate count
        n = max(len(candidates), 1)
        entropy = -sum((1/n) * math.log2(1/n) for _ in range(n))

        # Pick the wildest candidate
        suggestion, base_warp = max(candidates, key=lambda x: x[1])

        # Add noise to warp distance
        warp_distance = base_warp + rng.gauss(0, 0.3)
        warp_distance = max(0.1, warp_distance)

        # I = ΔL · H(P)
        intensity = warp_distance * entropy

        priority = min(10, max(1, int(intensity)))

        eap_template = rng.choice(EAP_TEMPLATES)
        eap_packet = eap_template.format(p=priority, h=entropy, dl=warp_distance)

        confidence = self._confidence_label(intensity)

        return WildInsight(
            suggestion=suggestion,
            intensity=round(intensity, 3),
            entropy=round(entropy, 3),
            warp_distance=round(warp_distance, 3),
            priority=priority,
            eap_packet=eap_packet,
            confidence=confidence,
        )

    def multi_intuition(self, context: str = "", count: int = 3) -> list[WildInsight]:
        """Generate multiple wild insights, sorted by intensity descending."""
        count = max(1, count)
        seen: set[str] = set()
        results: list[WildInsight] = []
        attempts = 0
        while len(results) < count and attempts < count * 4:
            insight = self.intuition(
                context=f"{context}_{attempts}",
                n_candidates=4,
                wild_threshold=2.0,
            )
            if insight.suggestion not in seen:
                seen.add(insight.suggestion)
                results.append(insight)
            attempts += 1
        return sorted(results, key=lambda x: x.intensity, reverse=True)

    @staticmethod
    def _confidence_label(intensity: float) -> str:
        if intensity >= 15:
            return "EXTREMELY_WILD 🌀"
        if intensity >= 10:
            return "VERY_WILD 🔥"
        if intensity >= 6:
            return "WILD ⚡"
        if intensity >= 3:
            return "MILDLY_WILD 🤔"
        return "BARELY_WILD 😴"

    def score(self, suggestion: str) -> WildInsight:
        """Score an arbitrary suggestion for wildness."""
        # Use suggestion length and character diversity as proxy for ΔL
        unique_chars = len(set(suggestion))
        warp_distance = min(10.0, unique_chars / 5.0 + len(suggestion) / 50.0)
        entropy = math.log2(max(2, len(suggestion.split())))
        intensity = warp_distance * entropy
        priority = min(10, max(1, int(intensity)))
        eap_packet = EAP_TEMPLATES[0].format(p=priority, h=entropy, dl=warp_distance)
        return WildInsight(
            suggestion=suggestion,
            intensity=round(intensity, 3),
            entropy=round(entropy, 3),
            warp_distance=round(warp_distance, 3),
            priority=priority,
            eap_packet=eap_packet,
            confidence=self._confidence_label(intensity),
        )
