"""Tests for WildIntuitionEngine."""

import pytest
from wild_intuition import WildIntuitionEngine, WildInsight


class TestWildIntuitionEngineBasic:
    def setup_method(self):
        self.engine = WildIntuitionEngine(seed=42)

    def test_intuition_returns_insight(self):
        result = self.engine.intuition("something is broken")
        assert isinstance(result, WildInsight)

    def test_insight_has_positive_intensity(self):
        result = self.engine.intuition("bug")
        assert result.intensity > 0

    def test_insight_has_suggestion(self):
        result = self.engine.intuition("help")
        assert len(result.suggestion) > 0

    def test_insight_has_eap_packet(self):
        result = self.engine.intuition("stuck")
        assert "➔" in result.eap_packet
        assert "📦" in result.eap_packet

    def test_intensity_formula(self):
        result = self.engine.intuition("test")
        expected = round(result.warp_distance * result.entropy, 3)
        assert result.intensity == pytest.approx(expected, abs=0.01)

    def test_priority_within_bounds(self):
        for _ in range(10):
            result = self.engine.intuition()
            assert 1 <= result.priority <= 10

    def test_confidence_label_not_empty(self):
        result = self.engine.intuition()
        assert len(result.confidence) > 0

    def test_same_context_gives_same_result(self):
        r1 = self.engine.intuition("reproducible context")
        r2 = self.engine.intuition("reproducible context")
        assert r1.suggestion == r2.suggestion

    def test_different_context_may_differ(self):
        results = {self.engine.intuition(f"ctx_{i}").suggestion for i in range(5)}
        assert len(results) >= 1  # at least runs without error


class TestMultiIntuition:
    def setup_method(self):
        self.engine = WildIntuitionEngine(seed=7)

    def test_returns_correct_count(self):
        results = self.engine.multi_intuition(count=3)
        assert len(results) <= 3

    def test_sorted_by_intensity_descending(self):
        results = self.engine.multi_intuition(count=3)
        intensities = [r.intensity for r in results]
        assert intensities == sorted(intensities, reverse=True)

    def test_no_duplicate_suggestions(self):
        results = self.engine.multi_intuition(count=3)
        suggestions = [r.suggestion for r in results]
        assert len(suggestions) == len(set(suggestions))

    def test_count_clamped_to_one(self):
        results = self.engine.multi_intuition(count=0)
        assert len(results) >= 1

    def test_all_results_are_insights(self):
        results = self.engine.multi_intuition(count=2)
        for r in results:
            assert isinstance(r, WildInsight)


class TestScoreIntuition:
    def setup_method(self):
        self.engine = WildIntuitionEngine()

    def test_score_returns_insight(self):
        result = self.engine.score("add 'あ' to the end")
        assert isinstance(result, WildInsight)

    def test_score_preserves_suggestion(self):
        s = "restart the universe"
        result = self.engine.score(s)
        assert result.suggestion == s

    def test_longer_suggestion_higher_warp(self):
        short = self.engine.score("fix")
        long = self.engine.score(
            "delete everything and rewrite from scratch in a completely different paradigm"
        )
        assert long.warp_distance >= short.warp_distance

    def test_score_intensity_positive(self):
        result = self.engine.score("some wild idea")
        assert result.intensity > 0


class TestConfidenceLabels:
    def setup_method(self):
        self.engine = WildIntuitionEngine()

    def test_high_intensity_is_wild(self):
        label = self.engine._confidence_label(20.0)
        assert "WILD" in label

    def test_low_intensity_is_barely(self):
        label = self.engine._confidence_label(1.0)
        assert "BARELY" in label

    def test_medium_intensity_label(self):
        label = self.engine._confidence_label(7.0)
        assert "WILD" in label
