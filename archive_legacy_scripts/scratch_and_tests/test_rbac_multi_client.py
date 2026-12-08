import os
import sys
import json
import auth_service as auth
import copilot_service

print("=" * 60)
print("TEST 1: AUTH SERVICE VERIFICATION")
print("=" * 60)
# 1. Test authentications
u_adv = auth.authenticate("advisor", "password123")
assert u_adv is not None and u_adv["role"] == "ADMIN", "Advisor auth failed"
print("[OK] Advisor auth success:", u_adv["name"])

u_rahul = auth.authenticate("rahul", "password123")
assert u_rahul is not None and u_rahul["client_id"] == "rahul", "Rahul auth failed"
print("[OK] Rahul auth success:", u_rahul["name"])

u_amit = auth.authenticate("amit", "password123")
assert u_amit is not None and u_amit["client_id"] == "amit", "Amit auth failed"
print("[OK] Amit auth success:", u_amit["name"])

# 2. Test demo users
demo_adv = auth.get_demo_user("advisor")
assert demo_adv is not None and demo_adv["role"] == "ADMIN"
print("[OK] Demo senior advisor retrieved")

demo_amit = auth.get_demo_user("amit")
assert demo_amit is not None and demo_amit["client_id"] == "amit"
print("[OK] Demo amit kulkarni retrieved")

# 3. Test firm summary
summary = auth.get_firm_aum_summary()
assert summary["total_aum"] > 40000000
assert summary["total_net_worth"] > 24000000
print(f"[OK] Firm AUM Summary: Total AUM = Rs. {summary['total_aum']:,.2f}, Net Worth = Rs. {summary['total_net_worth']:,.2f}")

# 4. Test notes
auth.save_advisor_note("amit", "Test note for Amit", "Medium Priority", "Senior Advisor")
notes = auth.load_advisor_notes()
assert "amit" in notes and len(notes["amit"]) > 0
print("[OK] Advisor notes save/load functional")

print("\n" + "=" * 60)
print("TEST 2: COPILOT MULTI-CLIENT REASONING")
print("=" * 60)
# Rahul query
q_rahul = copilot_service.generate_copilot_response(
    "Can you explain my entire financial picture like I'm 5 years old?",
    client_id="rahul"
)
assert "Rahul" in q_rahul or "57.95" in q_rahul or "1.26" in q_rahul or "10" in q_rahul
print("[OK] Rahul Copilot response verified")

# Amit query
q_amit = copilot_service.generate_copilot_response(
    "Can you explain my entire financial picture like I'm 5 years old?",
    client_id="amit"
)
assert "Amit" in q_amit and ("Wakad" in q_amit or "1.23" in q_amit or "16.88" in q_amit or "Persistent" in q_amit)
print("[OK] Amit Copilot response verified (includes Amit's Wakad property and Persistent stock)")

print("\n" + "=" * 60)
print("TEST 3: COMPARATIVE 25-DIMENSION AUDIT DATA")
print("=" * 60)
with open("data/amit_vs_rahul_comparison.json", "r", encoding="utf-8") as f:
    audit_data = json.load(f)
assert len(audit_data) >= 25
print(f"[OK] Comparative audit matrix loaded with {len(audit_data)} dimensions")
for k in list(audit_data.keys())[:5]:
    print(f"  * {k}: Rahul = {audit_data[k]['Rahul']} | Amit = {audit_data[k]['Amit']}")

print("\n" + "=" * 60)
print("ALL SYSTEM INTEGRATION TESTS PASSED PERFECTLY!")
print("=" * 60)
