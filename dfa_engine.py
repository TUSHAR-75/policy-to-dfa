class DFA:
    def __init__(self, spec):
        self.states = spec["states"]
        self.transitions = spec["transitions"]
        self.start = spec["start_state"]
        self.accept = spec["accept_states"]
        self.reject = spec["reject_states"]

    def run(self, inputs):
        current = self.start
        path = [current]

        for symbol in inputs:
            if current not in self.transitions:
                return "REJECTED", path

            if symbol not in self.transitions[current]:
                return "REJECTED", path

            current = self.transitions[current][symbol]
            path.append(current)

        if current in self.accept:
            return "ACCEPTED", path
        else:
            return "REJECTED", path
