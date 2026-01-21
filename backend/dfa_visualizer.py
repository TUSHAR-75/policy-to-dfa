from graphviz import Digraph

def draw_sample_dfa():
    dot = Digraph(comment="Sample DFA")

    # States
    dot.node("START", "START")
    dot.node("AUTH", "AUTH")
    dot.node("TRAINED", "TRAINED")
    dot.node("GRANTED", "GRANTED", shape="doublecircle")
    dot.node("REJECTED", "REJECTED")

    # Start arrow
    dot.node("BEGIN", "", shape="none")
    dot.edge("BEGIN", "START")

    # Transitions
    dot.edge("START", "AUTH", label="login_ok")
    dot.edge("AUTH", "TRAINED", label="training_ok")
    dot.edge("TRAINED", "GRANTED", label="gear_ok")

    # Fail transitions
    dot.edge("START", "REJECTED", label="fail")
    dot.edge("AUTH", "REJECTED", label="fail")
    dot.edge("TRAINED", "REJECTED", label="fail")

    # Render
    dot.render("sample_dfa", format="png", cleanup=True)

    print("DFA diagram generated: sample_dfa.png")

if __name__ == "__main__":
    draw_sample_dfa()
