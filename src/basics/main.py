from fasthtml.common import Script, Link, fast_app

from basics.api import app as api_app
from basics.ui import route_ui

# fast_app automatically includes Pico CSS for modern default styling
app, rt = fast_app(
    hdrs=(
        Script(src="/static/plotly-2.32.0.min.js"),
        Link(
            rel="icon",
            href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🐛</text></svg>",
        ),
    )
)

# Register UI
route_ui(rt)

# Mount API
app.mount("/api", api_app)
