"""LangGraph nodes performing the individual verification steps.

The five agent ``run`` coroutines are re-exported here under aliased names so
the graph builder can wire them up without each call site importing five
submodules:

    from veriagent.agents import ocr_run, validator_run, cross_ref_run, fraud_run, report_run

Real implementations land in subsequent tasks; for now each ``run`` is a
state-passthrough stub.
"""

from veriagent.agents.cross_ref_agent import run as cross_ref_run
from veriagent.agents.fraud_agent import run as fraud_run
from veriagent.agents.ocr_agent import run as ocr_run
from veriagent.agents.report_agent import run as report_run
from veriagent.agents.validator_agent import run as validator_run

__all__ = [
    "cross_ref_run",
    "fraud_run",
    "ocr_run",
    "report_run",
    "validator_run",
]
