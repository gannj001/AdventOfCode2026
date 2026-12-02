def walk_the_waypoints(start, end):
    waypoints = "roygbvroygbv"
    i = waypoints.index(start)
    j = waypoints.index(end, i+1)
    return j - i

def create_longest_route(route):
    "roygbv"
    counts = {
        "r": 0,
        "v": 0,
        "b": 0,
        "g": 0,
        "y": 0,
        "o": 0
    }
    for x in route:
        counts[x] += 1
    longest_route = ""
    for k,v in counts.items():
        longest_route += k*v
    return longest_route

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        route = f.read()
    last_waypoint = "r"
    distance = 0
    for x in range(len(route)-1):
        distance += walk_the_waypoints(last_waypoint, route[x])
        last_waypoint = route[x]
    print(f"Answer #1: {distance}")

    longest_route = create_longest_route(route)
    last_waypoint = "r"
    longest_distance = 0
    for x in range(len(longest_route)):
        
        step = walk_the_waypoints(last_waypoint, longest_route[x])
        longest_distance += step
        print(last_waypoint, longest_route[x], step)

        last_waypoint = longest_route[x]
    print(longest_route)
    print(f"Answer #2: {longest_distance}")