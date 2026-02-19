import datetime

def verify_energy_yield(consumer_id, kw_consumed, source_type, grid_load_factor):
    FIDELITY_THRESHOLD = 0.90
    print(f"--- ANALYZING GRID FIDELITY FOR: {consumer_id} ---")
    if source_type.upper() == "RENEWABLE" and grid_load_factor >= FIDELITY_THRESHOLD:
        status = "CERTIFIED: 100% RENEWABLE YIELD"
        yield_credit = kw_consumed * 0.05
    else:
        status = "DENIED: GRID IMPURITY DETECTED"
        yield_credit = 0.0
    return {
        "timestamp": str(datetime.datetime.now()),
        "consumer": consumer_id,
        "energy_status": status,
        "sovereign_credits_accrued": f""
    }

receipt = verify_energy_yield("MILL-DELL-01", kw_consumed=5000, source_type="RENEWABLE", grid_load_factor=0.94)
print(receipt)
