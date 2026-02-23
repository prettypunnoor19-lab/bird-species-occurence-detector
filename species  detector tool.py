import pandas as pd
import geopandas as gpd
import plotly.express as px
import tkinter as tk
from tkinter import ttk
import webbrowser
from shapely.geometry import Point  # Import the Point class


def get_bird_species_data():
    # Your existing code for retrieving bird species data
    # ...
    state_province = state_province_entry.get()
    detail_choice = detail_choice_var.get()

    state_data = data[data['stateProvince'] == state_province]
    result_text = ""

    if state_data.empty:
        result_text = f"No bird species found in {state_province}"
    else:
        if detail_choice == 'Taxonomy':
            bird_species_details = state_data[['scientificName', 'kingdom', 
                                               'phylum', 'class', 'order', 'family', 
                                               'genus', 'species']]
            if not bird_species_details.empty:
                result_text += f"Bird species in {state_province}:\n\n"
                for _, row in bird_species_details.iterrows():
                    result_text += f"Scientific Name: {row['scientificName']}\n"
                    result_text += f"Kingdom: {row['kingdom']}\n"
                    result_text += f"Phylum: {row['phylum']}\n"
                    result_text += f"Class: {row['class']}\n"
                    result_text += f"Order: {row['order']}\n"
                    result_text += f"Family: {row['family']}\n"
                    result_text += f"Genus: {row['genus']}\n"
                    result_text += f"Species: {row['species']}\n\n"
        elif detail_choice == 'Geospatial':
            geospatial_info = state_data[['decimalLatitude', 'decimalLongitude',
                                          'locality']]
            if not geospatial_info.empty:
                result_text += "Geospatial Information:\n"
                for _, row in geospatial_info.iterrows():
                    result_text += f"Latitude: {row['decimalLatitude']}\n"
                    result_text += f"Longitude: {row['decimalLongitude']}\n"
                    result_text += f"Locality: {row['locality']}\n\n"
        else:
            result_text = "Invalid choice. Please select a detail choice."

    result_entry.config(state='normal')
    result_entry.delete(1.0, 'end')
    result_entry.insert('end', result_text)
    result_entry.config(state='disabled')    

def show_taxonomy_plot():
    df = pd.read_excel("C:\\COS480 Final Project\\species occurences.xlsx")
    cleaned_df = df.dropna()
    fig = px.sunburst(
        cleaned_df,
        path=['kingdom', 'phylum', 'class', 'family', 'genus'],
        values='numberOfOccurrences',
        maxdepth=6,
        color_discrete_sequence=px.colors.qualitative.Dark24
    )
    fig.show()
    
def show_india_occurrence_plot():
        india_state = india_state_entry.get()
        india_df = pd.read_excel("C:\\COS480 Final Project\\india aves 2022 new.xlsx")
        species_df = pd.read_excel("C:\\COS480 Final Project\\species occurences.xlsx")
        india_df = india_df.fillna(0)
        species_df = species_df.fillna(0)
        result_df = pd.merge(india_df, species_df, on='scientificName', how='outer')
        result_df = result_df.dropna()
        aggregated_df = result_df.groupby(['stateProvince', 'month'])['numberOfOccurrences'].sum().reset_index()
        aggregated_df['month'] = aggregated_df['month'].astype(int)
        
    
        if india_state:
            filtered_df = aggregated_df[aggregated_df['stateProvince'] == india_state]
            fig = px.bar(filtered_df, x='month', y='numberOfOccurrences',
                         labels={'numberOfOccurrences': 'Number of Occurrences'},
                         title=f'Monthly Bird Species Occurrences in {india_state}')
            fig.show()
        else:
            print("Please enter a valid India State.")
            
def show_species_distribution_map():
    # Load species distribution data

    # Convert latitude and longitude to Point objects
    geometry = [Point(xy) for xy in zip(data['decimalLongitude'], data['decimalLatitude'])]

    # Create a GeoDataFrame from the data
    gdf = gpd.GeoDataFrame(data, geometry=geometry)

    # Set the coordinate reference system (CRS) for the GeoDataFrame
    gdf.crs = "EPSG:4326"  # WGS84

    # Create a base world map using Plotly
    world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))

    # Plot species distribution points on top of the world map
    fig = px.scatter_geo(
        gdf,
        lon='decimalLongitude',
        lat='decimalLatitude',
        color_discrete_sequence=['red'],
        title='Species Distribution Map'
    )

    # Customize the map appearance
    fig.update_geos(showcoastlines=True, coastlinecolor="Black", showland=True, 
                    landcolor="lightgray")
    fig.update_layout(geo=dict(showframe=False))

    # Display the map
    fig.show()


# Load species distribution data (Replace with your data file path)
data = pd.read_csv("C:\\Users\\PRETTY MATHEW\\Downloads\\combined_occurrences GBIF data.csv")

# Create the GUI window
window = tk.Tk()
window.title("Bird Species Taxonomy/Occurrence Detector")

mainframe = ttk.Frame(window, padding="10")
mainframe.grid(column=0, row=0, sticky=(tk.N, tk.W, tk.E, tk.S))

# ... (your existing code)
window.columnconfigure(0, weight=1)
window.rowconfigure(0, weight=1)

state_province_label = ttk.Label(mainframe, text="State or Province:")
state_province_label.grid(column=1, row=1, sticky=tk.W)
state_province_entry = ttk.Entry(mainframe)
state_province_entry.grid(column=2, row=1, columnspan=2, sticky=(tk.W, tk.E))

detail_choice_label = ttk.Label(mainframe, text="Detail Choice:")
detail_choice_label.grid(column=1, row=2, sticky=tk.W)
detail_choice_var = tk.StringVar(value="Taxonomy")
detail_choice_combobox = ttk.Combobox(mainframe, textvariable=detail_choice_var,
                                      values=["Taxonomy", "Geospatial"])
detail_choice_combobox.grid(column=2, row=2, columnspan=2, sticky=(tk.W, tk.E))

india_state_label = ttk.Label(mainframe, text="India State:")
india_state_label.grid(column=1, row=6, sticky=tk.W)
india_state_entry = ttk.Entry(mainframe)
india_state_entry.grid(column=2, row=6, columnspan=2, sticky=(tk.W, tk.E))

result_label = ttk.Label(mainframe, text="Result:")
result_label.grid(column=1, row=3, sticky=tk.W)
result_entry = tk.Text(mainframe, wrap='word', width=40, height=10)
result_entry.grid(column=2, row=3, columnspan=2, sticky=(tk.W, tk.E))
result_entry.config(state='disabled')

convert_button = ttk.Button(mainframe, text="Get Data", command=get_bird_species_data)
convert_button.grid(column=2, row=4, sticky=tk.W)

map_button = ttk.Button(mainframe, text="Show Map", command=show_species_distribution_map)
map_button.grid(column=2, row=8, sticky=tk.W)

# Create the "Taxonomy" button
taxonomy_button = ttk.Button(mainframe, text="Taxonomy Graph", command=show_taxonomy_plot)
taxonomy_button.grid(column=2, row=5, sticky=tk.W)

india_occurrence_button = ttk.Button(mainframe, text="India Occurrence Plot", command=show_india_occurrence_plot)
india_occurrence_button.grid(column=2, row=7, sticky=tk.W)

for child in mainframe.winfo_children():
    child.grid_configure(padx=5, pady=5)

state_province_entry.focus()
window.mainloop()
