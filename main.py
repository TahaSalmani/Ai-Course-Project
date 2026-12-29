from data.sample_city import COORDS, GRAPH, PHARMACIES

from src.local_search import hill_climbing
from src.search_algorithms import bfs, ucs, astar


def run_scenario(start_node, wanted):

    print("\nStart:", start_node)
    print("Wanted drugs:", wanted)


    bfs_result = bfs(start_node, wanted)

    if bfs_result is not None:
        print("BFS cost:", bfs_result.cost)
        print("BFS expanded:", bfs_result.expanded)
        print("BFS steps:", len(bfs_result.path))
    else:
        print("BFS: No path found")

    ucs_result = ucs(start_node, wanted)

    if ucs_result is not None:
        print("UCS cost:", ucs_result.cost)
        print("UCS expanded:", ucs_result.expanded)
        print("UCS steps:", len(ucs_result.path))
    else:
        print("UCS: No path found")

    astar_result = astar(start_node, wanted)

    if astar_result is not None:
        print("A* cost:", astar_result.cost)
        print("A* expanded:", astar_result.expanded)
        print("A* steps:", len(astar_result.path))
    else:
        print("A*: No path found")

    hill_result = hill_climbing(start_node, wanted)

    print("Hill Climbing cost:", hill_result.cost)
    print("Hill Climbing missing drugs:", hill_result.missing_drugs)
    print("Hill Climbing steps:", hill_result.steps)


def main():

    print("Loaded city information:")

    print("Number of nodes:", len(COORDS))
    print("Number of connections:", len(GRAPH))
    print("Number of pharmacies:", len(PHARMACIES))

    run_scenario("N0", {"Drug_A"})

    run_scenario("N0", {"Drug_A", "Drug_B"})


if __name__ == "__main__":
    main()