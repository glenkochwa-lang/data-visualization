import plotly.graph_objects as go

fig = go.Figure()

fig.add_trace(go.Scatter(x=[1,2,3], y=[4,1,2],
                         mode='lines+markers',
                         name='Line 1'))

fig.update_layout(title="Custom Plot")

fig.show()