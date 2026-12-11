import networkx as nx

# City bus network
BUS_STOPS = {
    "Majestic": (13.0, 5.0),
    "Shivajinagar": (16.0, 9.0),
    "Vidhana Soudha": (12.0, 10.0),
    "Cubbon Park": (9.0, 8.0),
    "Lalbagh": (7.0, 3.0),
    "Jayanagar": (4.0, 1.0),
    "Banashankari": (1.0, 0.0),
    "Indiranagar": (20.0, 7.0),
    "Koramangala": (15.0, 1.0),
    "BTM Layout": (10.0, -1.0),
    "Whitefield": (27.0, 5.0),
    "Electronic City": (12.0, -7.0)
}

# Connections and approximate distances in kilometres
ROUTES = [
    ("Majestic", "Shivajinagar", 3),
    ("Majestic", "Vidhana Soudha", 2),
    ("Majestic", "Cubbon Park", 2),
    ("Cubbon Park", "Lalbagh", 4),
    ("Lalbagh", "Jayanagar", 3),
    ("Jayanagar", "Banashankari", 4),
    ("Shivajinagar", "Indiranagar", 5),
    ("Indiranagar", "Whitefield", 12),
    ("Shivajinagar", "Koramangala", 7),
    ("Koramangala", "BTM Layout", 3),
    ("BTM Layout", "Electronic City", 8),
    ("Lalbagh", "BTM Layout", 4),
    ("Vidhana Soudha", "Shivajinagar", 2),
    ("Koramangala", "Indiranagar", 6),
    ("Whitefield", "Electronic City", 18)
]

def create_bus_graph():
    graph = nx.Graph()

    for stop, position in BUS_STOPS.items():
        graph.add_node(stop, pos=position)

    for source, destination, distance in ROUTES:
        graph.add_edge(
            source,
            destination,
            weight=distance
        )

    return graph