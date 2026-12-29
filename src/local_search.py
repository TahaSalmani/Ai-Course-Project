from dataclasses import dataclass

from data.sample_city import GRAPH
from src.problem import State, actions, is_goal, step


@dataclass
class LocalSearchResult:
    path: list
    cost: float
    missing_drugs: int
    steps: int


def evaluate(path, wanted):

    found = set()
    total_cost = 0

    for action in path:

        drug = action[1]
        cost = action[2]

        total_cost += cost

        if drug is not None:
            found.add(drug)

    missing = 0

    for drug in wanted:
        if drug not in found:
            missing += 1

    score = total_cost + missing * 100

    return score, missing


def initial_path(start_node, wanted, max_steps=12):

    state = State(start_node, frozenset())
    path = []

    for i in range(max_steps):

        if is_goal(state, wanted):
            break

        possible_actions = actions(state, wanted)

        if len(possible_actions) == 0:
            break

        chosen_action = possible_actions[0]

        for action in possible_actions:

            if action[1] is not None:
                chosen_action = action
                break

        path.append(chosen_action)

        state = step(state, chosen_action)

    return path


def hill_climbing(start_node, wanted, max_steps=12):

    current_path = initial_path(start_node, wanted, max_steps)

    current_score, missing = evaluate(current_path, wanted)

    steps = 0

    while steps < max_steps:

        steps += 1

        neighbors = []

        if len(current_path) > 1:

            shorter_path = current_path[:-1]

            neighbors.append(shorter_path)

        if len(current_path) > 0:

            if len(current_path) == 1:
                previous_node = start_node
            else:
                previous_node = current_path[-2][0]

            for next_node, cost in GRAPH.get(previous_node, []):

                new_path = current_path[:-1]

                new_action = (next_node, None, cost)

                new_path.append(new_action)

                neighbors.append(new_path)

        best_path = current_path
        best_score = current_score
        best_missing = missing

        for path in neighbors:

            score, missing_count = evaluate(path, wanted)

            if score < best_score:

                best_score = score
                best_path = path
                best_missing = missing_count

        if best_score >= current_score:
            break

        current_path = best_path
        current_score = best_score
        missing = best_missing

    total_cost = 0

    for action in current_path:
        total_cost += action[2]

    return LocalSearchResult(
        path=current_path,
        cost=total_cost,
        missing_drugs=missing,
        steps=steps
    )