"""DeepEval: LLM-as-judge metrics beyond accuracy - faithfulness and relevancy."""
from deepeval import evaluate
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase

test_case = LLMTestCase(
    input="What dark thrillers do critics recommend?",
    actual_output="Critics highlight Se7en for its relentless atmosphere (noir_fan, 9/10).",
    retrieval_context=["Review by noir_fan (9/10): Relentlessly grim and rain-soaked..."],
)
evaluate([test_case], [FaithfulnessMetric(threshold=0.7),
                       AnswerRelevancyMetric(threshold=0.8)])
