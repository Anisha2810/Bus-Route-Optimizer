
import streamlit as st
import networkx as nx
import plotly.graph_objects as go
import pandas as pd

from graph_data import create_bus_graph
from algorithms import bfs_shortest_route, dijkstra_shortest_route


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CityFlow | Bus Route Optimiser",
    page_icon="🚌",
    layout="wide"
)

st.title("🚌 CityFlow – Intelligent Bus Route Optimiser")
st.caption("Smart urban mobility using BFS and Dijkstra's shortest-path algorithms.")

graph = create_bus_graph()
bus_stops = list(graph.nodes())


# ---------------- SIDEBAR ----------------

st.sidebar.title("Route Planner")
st.sidebar.write("Select your journey.")

source = st.sidebar.selectbox(
    "Starting Bus Stop",
    bus_stops,
    index=0
)

destination_options = [
    stop for stop in bus_stops if stop != source
]

destination = st.sidebar.selectbox(
    "Destination Bus Stop",
    destination_options
)

priority = st.sidebar.radio(
    "Your Travel Priority",
    ["Shortest Distance", "Fewer Stops"]
)

find_route = st.sidebar.button(
    "Find Best Route",
    type="primary",
    use_container_width=True
)


# ---------------- GRAPH VISUALIZATION ----------------

def create_network_plot(graph, bfs_result=None, dijkstra_result=None):

    positions = nx.get_node_attributes(graph, "pos")

    edge_x = []
    edge_y = []

    for u, v in graph.edges():
        x0, y0 = positions[u]
        x1, y1 = positions[v]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    fig = go.Figure()

    # All network connections
    fig.add_trace(go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        line=dict(color="#AAB4C3", width=2),
        hoverinfo="none",
        name="Bus connections"
    ))

    # Distance labels
    for u, v, data in graph.edges(data=True):
        x0, y0 = positions[u]
        x1, y1 = positions[v]

        fig.add_annotation(
            x=(x0 + x1) / 2,
            y=(y0 + y1) / 2,
            text=f'{data["weight"]} km',
            showarrow=False,
            font=dict(size=10, color="gray")
        )

    # BFS route
    if bfs_result:
        path = bfs_result["path"]
        x = [positions[node][0] for node in path]
        y = [positions[node][1] for node in path]

        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode="lines+markers",
            line=dict(color="#F59E0B", width=5),
            marker=dict(size=10),
            name="BFS Route"
        ))

    # Dijkstra route
    if dijkstra_result:
        path = dijkstra_result["path"]
        x = [positions[node][0] for node in path]
        y = [positions[node][1] for node in path]

        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode="lines+markers",
            line=dict(color="#10B981", width=3, dash="dash"),
            marker=dict(size=8),
            name="Dijkstra Route"
        ))

    # Bus stop labels
    node_x = [positions[node][0] for node in graph.nodes()]
    node_y = [positions[node][1] for node in graph.nodes()]

    fig.add_trace(go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=list(graph.nodes()),
        textposition="top center",
        marker=dict(
            size=13,
            color="#2563EB",
            line=dict(width=1, color="white")
        ),
        name="Bus Stops"
    ))

    fig.update_layout(
        title="Interactive City Bus Network",
        height=550,
        template="plotly_white",
        showlegend=True,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    return fig


# ---------------- ROUTE COMPARISON ----------------

if find_route:

    if source == destination:
        st.warning("Please select two different bus stops.")

    else:
        bfs_result = bfs_shortest_route(
            graph, source, destination
        )

        dijkstra_result = dijkstra_shortest_route(
            graph, source, destination
        )

        if bfs_result is None or dijkstra_result is None:
            st.error("No route found between these stops.")

        else:

            st.subheader("Your Journey")
            st.write(f"**From:** {source} → **To:** {destination}")

            # Metrics
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "BFS Distance",
                f'{bfs_result["distance"]} km'
            )

            col2.metric(
                "Dijkstra Distance",
                f'{dijkstra_result["distance"]} km'
            )

            col3.metric(
                "BFS Connections",
                bfs_result["stops"]
            )

            col4.metric(
                "Dijkstra Connections",
                dijkstra_result["stops"]
            )

            # Route details
            st.subheader("Route Details")

            left, right = st.columns(2)

            with left:
                st.markdown("### 🟠 BFS Route")
                st.write(" → ".join(bfs_result["path"]))
                st.caption("Optimises the number of connections.")

            with right:
                st.markdown("### 🟢 Dijkstra Route")
                st.write(" → ".join(dijkstra_result["path"]))
                st.caption("Optimises total travel distance.")

            # Smart decision engine
            st.divider()
            st.subheader("🧠 Smart Route Decision Engine")

            if priority == "Shortest Distance":
                selected = dijkstra_result
                reason = "Dijkstra is selected because your priority is minimum total distance."

            else:
                selected = bfs_result
                reason = "BFS is selected because your priority is the minimum number of connections."

            st.success(
                f'**Recommended Route:** {" → ".join(selected["path"])}'
            )

            st.info(
                f'{reason} Total distance: {selected["distance"]} km | '
                f'Connections: {selected["stops"]}.'
            )

            # Network graph
            st.divider()
            st.subheader("📍 Visual Route Network")

            fig = create_network_plot(
                graph,
                bfs_result,
                dijkstra_result
            )

            st.plotly_chart(fig, use_container_width=True)

            st.caption(
                "Orange = BFS route | Green = Dijkstra route | "
                "Gray = Other bus connections. "
                "Distances are illustrative prototype values."
            )

            # Comparison table
            st.divider()
            st.subheader("📊 Algorithm Performance Comparison")

            comparison = pd.DataFrame({
                "Parameter": [
                    "Total Distance (km)",
                    "Number of Connections",
                    "Execution Time (seconds)"
                ],
                "BFS": [
                    bfs_result["distance"],
                    bfs_result["stops"],
                    bfs_result["execution_time"]
                ],
                "Dijkstra": [
                    dijkstra_result["distance"],
                    dijkstra_result["stops"],
                    dijkstra_result["execution_time"]
                ]
            })

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            # Execution time chart
            time_data = pd.DataFrame({
                "Algorithm": ["BFS", "Dijkstra"],
                "Execution Time (seconds)": [
                    bfs_result["execution_time"],
                    dijkstra_result["execution_time"]
                ]
            })

            st.bar_chart(
                time_data,
                x="Algorithm",
                y="Execution Time (seconds)"
            )

            # Explanation
            st.subheader("💡 Route Analysis")

            if bfs_result["distance"] < dijkstra_result["distance"]:
                st.write(
                    "BFS uses fewer connections but, in this result, "
                    "its total distance is shorter as well."
                )

            elif bfs_result["distance"] > dijkstra_result["distance"]:
                st.write(
                    "BFS may use fewer connections, but its route "
                    "covers a greater total distance."
                )

            else:
                st.write(
                    "Both algorithms found routes with the same total distance."
                )

            st.caption(
                "Note: Execution times depend on hardware and graph size. "
                "They are measurements for this individual run, not a benchmark."
            )

else:

    st.info(
        "Select your starting point, destination and travel priority, "
        "then click Find Best Route."
    )

    st.plotly_chart(
        create_network_plot(graph),
        use_container_width=True
    )

    st.markdown("### About CityFlow")

    col1, col2, col3 = st.columns(3)

    col1.metric("Bus Stops", graph.number_of_nodes())
    col2.metric("Connections", graph.number_of_edges())
    col3.metric("Algorithms", 2)
