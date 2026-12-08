import pandas as pd
import folium
from folium.plugins import MarkerCluster
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("new_data_with_coordinates.csv")

# Clean flight price column (remove commas and convert to int)
df['Flight Price'] = df['Flight Price'].str.replace(",", "").astype(int)

# Create a base map centered on India
india_map = folium.Map(
    location=[22.0, 78.0],
    zoom_start=5,
    tiles='https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}',
    attr='Tiles &copy; Esri &mdash; Esri, DeLorme, NAVTEQ'
)

                                         
# Add a marker cluster for airports
marker_cluster = MarkerCluster().add_to(india_map)

# Add origin and destination markers
for _, row in df.iterrows():
    origin = [row['Origin Latitude'], row['Origin Longitude']]
    destination = [row['Destination Latitude'], row['Destination Longitude']]
    
    # Add origin marker
    folium.Marker(
        location=origin,
        popup=f"Origin: {row['Origin']} ({row['Company']})",
        icon=folium.Icon(color='green', icon='plane', prefix='fa')
    ).add_to(marker_cluster)
    
    # Add destination marker
    folium.Marker(
        location=destination,
        popup=f"Destination: {row['Destination']} ({row['Company']})",
        icon=folium.Icon(color='red', icon='plane', prefix='fa')
    ).add_to(marker_cluster)
    
    # Draw flight path
    folium.PolyLine(
        locations=[origin, destination],
        color='blue',
        weight=2,
        tooltip=f"{row['Company']} | ₹{row['Flight Price']} | {row['Duration Time']}"
    ).add_to(india_map)

# Save the map
india_map.save("flight_routes_map.html")
print("✅ Flight route map saved as 'flight_routes_map.html'")

# Optional: Plot top 10 most frequent routes
route_counts = df.groupby(['Origin', 'Destination']).size().reset_index(name='Count')
top_routes = route_counts.sort_values(by='Count', ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top_routes['Origin'] + " → " + top_routes['Destination'], top_routes['Count'], color='skyblue')
plt.xlabel("Number of Flights")
plt.title("Top 10 Most Frequent Flight Routes")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_routes_chart.png")
plt.show()