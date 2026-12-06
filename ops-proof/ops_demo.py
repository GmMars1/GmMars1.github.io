"""GmMars Ops: a local review queue with fictional work and no integrations."""

import argparse
from dataclasses import asdict, dataclass
from itertools import product
import json

JOBS = {
    "review": "Review sample release notes",
    "access": "Check sample page accessibility",
}
RULES = {
    "pending": {"approve": "approved", "hold": "held"},
    "held": {"reopen": "pending"},
    "approved": {"complete": "completed"},
    "completed": {},
}


@dataclass(frozen=True)
class Receipt:
    job_id: str
    action: str
    before: str
    after: str


class Queue:
    def __init__(self):
        self.states = dict.fromkeys(JOBS, "pending")
        self.receipts = []

    def apply(self, job_id, action):
        if job_id not in self.states:
            raise ValueError(f"Unknown job: {job_id}")
        before = self.states[job_id]
        if action not in RULES[before]:
            raise ValueError(f"Cannot {action} a {before} job")
        after = RULES[before][action]
        result = Receipt(job_id, action, before, after)
        self.states[job_id] = after
        self.receipts.append(result)
        return result


def export_graph():
    """Generate the browser's allowed transitions from the Python engine."""
    graph = {}
    for combination in product(RULES, repeat=len(JOBS)):
        state = dict(zip(JOBS, combination))
        moves = {}
        for job_id in JOBS:
            for action in RULES[state[job_id]]:
                queue = Queue()
                queue.states = state.copy()
                receipt = queue.apply(job_id, action)
                moves[f"{job_id}:{action}"] = {
                    "next": "|".join(queue.states.values()),
                    "receipt": asdict(receipt),
                }
        graph["|".join(combination)] = {"states": state, "moves": moves}
    return {"jobs": JOBS, "initial": "|".join(Queue().states.values()),
            "states": graph}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("moves", nargs="*", help="Actions like review:approve")
    parser.add_argument("--graph", action="store_true",
                        help="Export the policy graph used by the browser demo")
    args = parser.parse_args(argv)
    if args.graph:
        if args.moves:
            parser.error("--graph takes no actions")
        print(json.dumps(export_graph(), sort_keys=True))
        return
    queue = Queue()
    moves = args.moves or ["review:approve", "review:complete", "access:hold"]
    for move in moves:
        job_id, separator, action = move.partition(":")
        if not separator:
            parser.error("Actions must be JOB:ACTION")
        try:
            queue.apply(job_id, action)
        except ValueError as error:
            parser.error(str(error))
    print(json.dumps({"states": queue.states,
                      "receipts": [asdict(item) for item in queue.receipts]},
                     indent=2))


if __name__ == "__main__":
    main()
