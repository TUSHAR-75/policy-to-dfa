from dfa_engine import DFA

dfa_spec = {
    "states": ["START", "AUTH", "TRAINED", "GRANTED", "REJECTED"],
    "start_state": "START",
    "accept_states": ["GRANTED"],
    "reject_states": ["REJECTED"],
    "transitions": {
        "START": {"login_ok": "AUTH", "fail": "REJECTED"},
        "AUTH": {"training_ok": "TRAINED", "fail": "REJECTED"},
        "TRAINED": {"gear_ok": "GRANTED", "fail": "REJECTED"},
    }
}

dfa = DFA(dfa_spec)

# Test case 1: valid path
result, path = dfa.run(["login_ok", "training_ok", "gear_ok"])
print("Result:", result)
print("Path:", path)

# Test case 2: invalid path
result, path = dfa.run(["login_ok", "fail"])
print("Result:", result)
print("Path:", path)