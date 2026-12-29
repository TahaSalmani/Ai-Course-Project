from collections import deque
from dataclasses import dataclass
import heapq

from src.problem import State, actions, heuristic, is_goal, step


@dataclass
class SearchResult:
    path: list
    cost: float
    expanded: int


def reconstruct(parent, goal):

    path = []
    current = goal

    while parent[current][0] is not None:

        previous_state = parent[current][0]
        action = parent[current][1]

        path.append(action)
        current = previous_state

    path.reverse()

    return path




def bfs(start_node, wanted): ##BFS

    start = State(start_node, frozenset())

    queue = deque()
    queue.append(start)

    parent = {}
    parent[start] = (None, None)

    costs = {}
    costs[start] = 0

    expanded = 0

    if is_goal(start, wanted):
        return SearchResult([], 0, 0)

    while len(queue) > 0:

        current = queue.popleft()
        expanded += 1

        possible_actions = actions(current, wanted)

        for action in possible_actions:

            next_state = step(current, action)

            if next_state in parent:
                continue

            parent[next_state] = (current, action)

            costs[next_state] = costs[current] + action[2]

            if is_goal(next_state, wanted):

                path = reconstruct(parent, next_state)

                return SearchResult(
                    path,
                    costs[next_state],
                    expanded
                )

            queue.append(next_state)

    return None



def ucs(start_node, wanted): ##UCS

    start = State(start_node, frozenset())

    queue = []
    heapq.heappush(queue, (0, start))

    parent = {}
    parent[start] = (None, None)

    costs = {}
    costs[start] = 0

    expanded = 0

    while len(queue) > 0:

        current_cost, current = heapq.heappop(queue)

        if current_cost > costs[current]:
            continue

        if is_goal(current, wanted):

            path = reconstruct(parent, current)

            return SearchResult(path, current_cost, expanded)

        expanded += 1

        possible_actions = actions(current, wanted)

        for action in possible_actions:

            next_state = step(current, action)

            new_cost = current_cost + action[2]

            if new_cost < costs.get(next_state, float("inf")):

                costs[next_state] = new_cost

                parent[next_state] = (current, action)

                heapq.heappush(
                    queue,
                    (new_cost, next_state)
                )

    return None




def astar(start_node, wanted): #A*

    start = State(start_node, frozenset())

    queue = []
    heapq.heappush(
        queue,
        (heuristic(start, wanted), 0, start)
    )

    parent = {}
    parent[start] = (None, None)

    costs = {}
    costs[start] = 0

    expanded = 0

    while len(queue) > 0:

        estimated_cost, current_cost, current = heapq.heappop(queue)

        if current_cost > costs[current]:
            continue

        if is_goal(current, wanted):

            path = reconstruct(parent, current)

            return SearchResult(path, current_cost, expanded)

        expanded += 1

        possible_actions = actions(current, wanted)

        for action in possible_actions:

            next_state = step(current, action)

            new_cost = current_cost + action[2]

            if new_cost < costs.get(next_state, float("inf")):

                costs[next_state] = new_cost

                parent[next_state] = (current, action)

                estimated_cost = new_cost + heuristic(next_state, wanted)

                heapq.heappush(
                    queue,
                    (estimated_cost, new_cost, next_state)
                )

    return None