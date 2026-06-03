import plotly.graph_objects as go
import numpy as np

# Generate complex 3D wave data
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**2 + y**2))

# Use graph_objects for fine-grained control
fig = go.Figure(data=[go.Surface(z=z, x=x, y=y, colorscale='Viridis')])

fig.update_layout(title='Complex 3D Surface Energy Plot',
                  scene=dict(xaxis_title='X Axis', yaxis_title='Y Axis', zaxis_title='Z Axis'),
                  width=800, height=800)
fig.show()