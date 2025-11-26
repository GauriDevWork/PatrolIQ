import plotly.express as px

def scatter_map(df, lat_col='Latitude', lon_col='Longitude', color='cluster'):
    fig = px.scatter_mapbox(df, lat=lat_col, lon=lon_col, color=color, zoom=10, height=600)
    fig.update_layout(mapbox_style='open-street-map')
    fig.update_layout(margin={'r':0,'t':0,'l':0,'b':0})
    return fig
