from dataclasses import dataclass
from data.sample_city import GRAPH, PHARMACIES, SUBSTITUTES, dist


@dataclass(frozen=True)
class State:
    node: str
    found: frozenset[str]


def actions(state: State, wanted: set[str]):

    moves = []

    for next_node, cost in GRAPH[state.node]:
        moves.append((next_node, None, cost))
    for pharmacy in PHARMACIES:
        if pharmacy.node == state.node:
            for drug in wanted:
                if drug in state.found:
                    continue
                alternatives = [drug]

                for alternative, _ in SUBSTITUTES.get(drug, []):
                    alternatives.append(alternative)
                for name in alternatives:

                    if pharmacy.stock.get(name, 0) > 0:
                        moves.append((state.node, drug, 0.0))
                        break

    return moves

def step(state: State, action):
    nxt, drug, _ = action
    found = state.found | ({drug} if drug else set())
    return State(nxt, found)


def is_goal(state: State, wanted: set[str]) -> bool:
    return wanted.issubset(state.found)


def heuristic(state: State, wanted: set[str]) -> float:
    rem = wanted - state.found
    if not rem:
        return 0.0
    dists = [dist(state.node, p.node) for p in PHARMACIES]
    return min(dists) if dists else 0.0
