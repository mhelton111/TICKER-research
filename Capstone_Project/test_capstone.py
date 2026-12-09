import copy
import unittest
from research_agent import committee_explanation, research_response
from yahoo_live import peer_summary
from capstone_engine import analyst_judgment, corporate_assessment, ai_review, policy_cap, research_context, validate_ai, decision, etf_estimates, valuation_scenario_distribution

class CapstoneTests(unittest.TestCase):
    def test_project1_dcf_known_answer_reconciles(self):
        # Reconciles the reused Project 1 base case before it is allowed to cap a portfolio sleeve.
        self.assertAlmostEqual(corporate_assessment()["intrinsic_value"], 637.42, places=2)

    def test_ai_review_is_guarded(self):
        self.assertTrue(validate_ai(ai_review())[0])

    def test_analyst_judgment_has_decision_and_compliance_boundaries(self):
        record = analyst_judgment()
        self.assertIn("defer", record["decision_view"].lower())
        self.assertIn("nonpublic", record["five_percent_trigger"].lower())

    def test_week3_published_training_case_reconciles(self):
        """Independent reconciliation of the published Week 3 five-year DCF case."""
        fcff = 100.0
        cashflows = []
        for growth in (.08, .06, .05, .04, .03):
            fcff *= 1 + growth
            cashflows.append(fcff)
        wacc, terminal_growth = .10, .03
        pv_explicit = sum(value / (1 + wacc) ** year for year, value in enumerate(cashflows, 1))
        pv_terminal = (cashflows[-1] * (1 + terminal_growth) / (wacc - terminal_growth)) / (1 + wacc) ** 5
        value_per_share = (pv_explicit + pv_terminal + 50 - 300) / 50
        self.assertAlmostEqual(value_per_share, 27.4974, places=4)

    def test_partial_october_observation_is_excluded_from_estimates(self):
        sleeves, _ = etf_estimates()
        # Reconciles the documented full-month-only calculation instead of
        # silently treating 2026-10-19 as a normal monthly return.
        self.assertAlmostEqual(sleeves["BIL"]["return"], 0.03725, places=4)

    def test_credential_free_explanation_does_not_change_decision(self):
        result = decision()
        explanation = committee_explanation(result)
        self.assertIn("credential-free", explanation)
        self.assertIn(result["committee_action"], explanation)
        self.assertIn("Evidence status", explanation)
        self.assertNotIn("Human review needed", explanation)

    def test_valuation_distribution_is_bounded_and_reconciles(self):
        distribution = valuation_scenario_distribution(scenarios=1_000)
        self.assertEqual(distribution["scenario_count"], 1_000)
        self.assertEqual(len(distribution["values"]), 1_000)
        self.assertAlmostEqual(
            distribution["overvalued_share"] + distribution["undervalued_share"] + distribution["at_price_share"],
            1.0,
            places=8,
        )
        self.assertLess(distribution["p10"], distribution["median"])
        self.assertLess(distribution["median"], distribution["p90"])

    def test_research_chat_refuses_unsourced_peer_price_claims(self):
        result = decision()
        distribution = valuation_scenario_distribution(scenarios=1_000)
        summary = {key: distribution[key] for key in ("scenario_count", "market_price", "overvalued_share", "undervalued_share")}
        response = research_response(result, "Is LLY cheaper than its peers?", research_context(), summary)
        self.assertIn("share price cannot be compared directly", response.lower())
        self.assertIn("Evidence status", response)
        self.assertNotIn("Human review needed", response)

    def test_research_agent_is_credential_free_and_source_bounded(self):
        result = decision()
        distribution = valuation_scenario_distribution(scenarios=1_000)
        summary = {key: distribution[key] for key in ("scenario_count", "market_price", "overvalued_share", "undervalued_share")}
        response = research_response(result, "Who are LLY competitors?", research_context(), summary)
        self.assertIn("Novo Nordisk", response)
        self.assertNotIn("API key", response)
        self.assertNotIn("http", response.lower())

    def test_research_agent_answers_broader_committee_topics(self):
        result = decision()
        distribution = valuation_scenario_distribution(scenarios=1_000)
        summary = {key: distribution[key] for key in ("scenario_count", "market_price", "overvalued_share", "undervalued_share")}
        response = research_response(
            result,
            "Explain LLY revenue guidance, retatrutide pipeline, reserve liquidity, and reversal triggers.",
            research_context(), summary,
        )
        for heading in ("Operating performance", "Pipeline", "Portfolio and mandate", "Committee action", "Evidence status"):
            self.assertIn(heading, response)

    def test_research_agent_cites_saved_clinical_context(self):
        result = decision()
        distribution = valuation_scenario_distribution(scenarios=1_000)
        summary = {key: distribution[key] for key in ("scenario_count", "market_price", "overvalued_share", "undervalued_share")}
        response = research_response(result, "What are the latest clinical pipeline updates?", research_context(), summary)
        self.assertIn("Cited saved clinical/pipeline sources", response)
        self.assertIn("https://", response)

    def test_live_peer_screen_calculates_only_from_supplied_fields(self):
        quotes = [
            {"ticker": "LLY", "trailing_pe": 40.0},
            {"ticker": "NVO", "trailing_pe": 20.0},
            {"ticker": "AMGN", "trailing_pe": 30.0},
        ]
        summary = peer_summary(quotes)
        self.assertEqual(summary["peer_median_trailing_pe"], 25.0)
        self.assertAlmostEqual(summary["lly_premium_to_peer_median"], 0.60, places=10)
        unavailable = peer_summary([{"ticker": "LLY", "trailing_pe": None}])
        self.assertIsNone(unavailable["peer_median_trailing_pe"])
        self.assertIsNone(unavailable["lly_premium_to_peer_median"])

    def test_committee_explanation_is_deterministic(self):
        result = decision()
        self.assertEqual(committee_explanation(result), committee_explanation(result))

    def test_post_boundary_ai_review_is_refused(self):
        invalid = copy.deepcopy(ai_review()); invalid["as_of"] = "2026-12-10"
        self.assertFalse(validate_ai(invalid)[0])

    def test_off_grid_ai_recommendation_is_refused(self):
        invalid = copy.deepcopy(ai_review()); invalid["recommended_cap"] = .10
        self.assertFalse(validate_ai(invalid)[0])

    def test_uncited_ai_review_is_refused(self):
        invalid = copy.deepcopy(ai_review()); invalid["citations"] = []
        self.assertFalse(validate_ai(invalid)[0])

    def test_dcf_gap_caps_lly(self):
        cap = policy_cap(corporate_assessment(), ai_review(), 0.0)
        self.assertEqual(cap["final_cap"], 0.0)

    def test_indirect_exposure_cannot_expand_cap(self):
        cap = policy_cap(corporate_assessment(.075, .04), ai_review(), .08)
        self.assertEqual(cap["final_cap"], 0.0)
    def test_cross_component_contradiction_is_visible(self): self.assertTrue(decision()["contradiction"])

    def test_selected_portfolio_meets_constraints(self):
        result = decision()["allocation"]
        self.assertIsNotNone(result)
        self.assertAlmostEqual(sum(result["weights"].values()), 1.0, places=8)
        self.assertGreaterEqual(result["return"], .065)
        self.assertGreaterEqual(result["reserve"], .03)
        self.assertAlmostEqual(result["historical_return"] - result["return"], .0125, places=8)

    def test_base_portfolio_reconciles_to_documented_result(self):
        result = decision()["allocation"]
        self.assertEqual(result["weights"], {"BIL": .50, "IEF": .0, "LQD": .0, "VTI": .45, "XLV": .05, "LLY": .0})

    def test_mandate_return_objective_changes_selected_allocation(self):
        conservative = decision(objective=.055)["allocation"]
        growth = decision(objective=.080)["allocation"]
        self.assertGreater(growth["return"], conservative["return"])
        self.assertLess(growth["reserve"], conservative["reserve"])

if __name__ == "__main__": unittest.main(verbosity=2)
