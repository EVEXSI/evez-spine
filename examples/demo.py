"""60-second demo: log events across domains, verify, tamper, watch it fail."""
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[1]))
from spine import Spine, EventDomain

s = Spine(domain="evez")
events = [
    ("FIRE_ROUND",    {"round": 89, "cv": 43},          EventDomain.COGNITION),
    ("STRIPE_CHARGE", {"amount_usd": 49.00},            EventDomain.REVENUE),
    ("AGENT_SPAWN",   {"agent": "SCOUT", "pid": 4412},  EventDomain.AGENT),
    ("AUDIT_PASS",    {"files": 623, "diffs": 0},       EventDomain.SECURITY),
]
for name, data, dom in events:
    s.log(name, data, domain=dom)
    print(f"logged {name:<14} domain={dom.value:<14} events={len(s.events)}")

ok, msg = s.verify_chain()
print(f"verify: {ok}  ({msg})")

s.events[0]["data"]["round"] = 999
ok2, msg2 = s.verify_chain()
print(f"after tamper: {ok2}  ({msg2})")
print("one wire. all domains. no deletes.")
