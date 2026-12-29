from dataclasses import dataclass
from data.sample_city import GRAPH, PHARMACIES, SUBSTITUTES, dist
@dataclass(frozen=True)
class State:
    node: str
    found: frozenset[str]


def actions(state: State, wanted: set[str]):
    moves = [(nxt, None, cost) for nxt, cost in GRAPH[state.node]]

    for p in PHARMACIES:
        if p.node != state.node:
            continue
        for drug in wanted - state.found:
            names = [drug] + [alt for alt, _ in SUBSTITUTES.get(drug, [])]
            if any(p.stock.get(n, 0) > 0 for n in names):
                moves.append((state.node, drug, 0.0))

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
