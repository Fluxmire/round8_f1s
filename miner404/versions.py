"""One lineage, thirteen judged steps: gpt-6-astra on steps 2, 5 and 7, a detail line on steps 6-13, gate notes on every
step, keep_dark; SAFETY 0.03, no credits held back for an end stage, step gate on Sol medium. The named-defect patch (add
'named' to the last step's info) and the rejected-change note (pipeline.REJECTED_KEPT) are in the code but switched off."""
from .pipeline import Draft, StagePlan, Step
from .prompts import DETAIL_NUDGE

SOL_X = (('gpt-6.1-sol', 'xhigh'),)
ASTRA = (('gpt-6-astra', 'high'),)
HIGH = ('gpt-6.1-sol', 'high')
XHIGH = ('gpt-6.1-sol', 'xhigh')

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=SOL_X, focus=('materials', 'shape'), fallback=HIGH, info=('gate',)),
        Step(rewrites=ASTRA, focus=('materials', 'shape'), fallback=XHIGH, info=('gate',)),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',)),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',)),
        Step(rewrites=ASTRA, fallback=XHIGH, info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'max'),), fallback=XHIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=ASTRA, fallback=XHIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, patch=True, info=('gate',), nudge=DETAIL_NUDGE),
        Step(rewrites=SOL_X, fallback=HIGH, patch=True, info=('gate',), nudge=DETAIL_NUDGE),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)
