import plotly.graph_objects as go

def make_sankey(df):
    service_totals = df.groupby("service", as_index=False)["cost_usd"].sum()
    services = service_totals["service"].tolist()
    labels = ["Total Cloud Cost"] + services
    source = [0] * len(services)
    target = list(range(1, len(services) + 1))
    values = service_totals["cost_usd"].astype(float).tolist()
    fig = go.Figure(data=[go.Sankey(
        node=dict(label=labels, pad=18, thickness=18),
        link=dict(source=source, target=target, value=values)
    )])
    fig.update_layout(title_text="Cloud cost allocation by service", font_size=12)
    return fig
