from graphviz import Digraph

def draw_dfa_from_spec(spec, filename="dfa"):
    dot = Digraph(comment="DFA")

    # Draw states
    for state in spec["states"]:
        if state in spec["accept_states"]:
            dot.node(state, state, shape="doublecircle")
        else:
            dot.node(state, state)

    # Start arrow
    dot.node("BEGIN", "", shape="none")
    dot.edge("BEGIN", spec["start_state"])

    # Draw transitions
    for src, transitions in spec["transitions"].items():
        for symbol, dst in transitions.items():
            dot.edge(src, dst, label=symbol)

    dot.render(filename, format="png", cleanup=True)
    print(f"DFA diagram generated: {filename}.png")

#old:
# from graphviz import Digraph

# # Sample DFA in JSON-like dictionary
# dfa_spec = {
#     "states": ["START", "AUTH", "TRAINED", "GRANTED", "REJECTED"],
#     "start_state": "START",
#     "accept_states": ["GRANTED"],
#     "reject_states": ["REJECTED"],
#     "transitions": {
#         "START": {"login_ok": "AUTH", "fail": "REJECTED"},
#         "AUTH": {"training_ok": "TRAINED", "fail": "REJECTED"},
#         "TRAINED": {"gear_ok": "GRANTED", "fail": "REJECTED"},
#     }
# }

# def draw_dfa_from_spec(spec, filename="dfa_from_json"):
#     dot = Digraph(comment="DFA from JSON")

#     # Draw states
#     for state in spec["states"]:
#         if state in spec["accept_states"]:
#             dot.node(state, state, shape="doublecircle")
#         else:
#             dot.node(state, state)

#     # Start arrow
#     dot.node("BEGIN", "", shape="none")
#     dot.edge("BEGIN", spec["start_state"])

#     # Draw transitions
#     for src, transitions in spec["transitions"].items():
#         for symbol, dst in transitions.items():
#             dot.edge(src, dst, label=symbol)

#     # Render
#     dot.render(filename, format="png", cleanup=True)
#     print(f"DFA diagram generated: {filename}.png")

# if __name__ == "__main__":
#     draw_dfa_from_spec(dfa_spec)
