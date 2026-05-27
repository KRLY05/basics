from fasthtml.common import (
    Form,
    Input,
    Button,
    Main,
    H2,
    Div,
    A,
    P,
    Script,
    H1,
    Article,
    Footer,
)
import plotly.express as px


def route_ui(rt):
    @rt("/")
    def get():
        form = Form(
            Input(name="user", placeholder="Username", required=True),
            Input(name="message", placeholder="Your message", required=True),
            Button("Send Message", type="submit"),
            hx_post="/submit",
            hx_target="#result",
            hx_swap="innerHTML",
        )

        return Main(
            Article(
                H1("Basics Message Board"),
                H2("Post a Message", style="font-weight: 500; font-size: 1.25rem;"),
                form,
                Div(id="result"),
                Footer(
                    A(
                        "View Analytics Board →",
                        href="/analytics-ui",
                        role="button",
                        cls="secondary",
                    )
                ),
                style="max-width: 600px; width: 100%; margin: 0 auto;",
            ),
            cls="container",
        )

    @rt("/submit", methods=["POST"])
    async def post(user: str, message: str):
        # Directly call the services layer
        from basics.schemas import MessageData
        import basics.services as services

        try:
            services.save_message(MessageData(user=user, message=message))
            return P(
                f"✨ Successfully posted message from {user}!",
                style="color: var(--pico-ins-color); font-weight: bold; margin-top: 1rem;",
            )
        except Exception as e:
            return P(
                f"❌ Error: {e}",
                style="color: var(--pico-del-color); font-weight: bold; margin-top: 1rem;",
            )

    @rt("/analytics-ui")
    def analytics_ui():
        # Directly call the services layer
        import basics.services as services

        try:
            df = services.get_hourly_analytics()
        except Exception:
            df = None

        if df is None or df.is_empty():
            return Main(
                Article(
                    H2("Messages Per Hour"),
                    P("No data available yet."),
                    Footer(
                        A("← Back to Board", href="/", role="button", cls="secondary")
                    ),
                    style="max-width: 600px; width: 100%; margin: 0 auto;",
                ),
                cls="container",
            )

        # Generate Plotly Chart directly from Polars DataFrame
        fig = px.bar(
            df,
            x="hour",
            y="count",
            labels={"hour": "Hour", "count": "Number of Messages"},
            template="plotly_dark",
        )
        graph_json = fig.to_json()
        chart_div_id = "plotly-chart"

        return Main(
            Article(
                H2("Messages Per Hour"),
                Div(id=chart_div_id),
                Script(f"""
                    var graph_data = {graph_json};
                    Plotly.newPlot('{chart_div_id}', graph_data.data, graph_data.layout, {{responsive: true, displayModeBar: false}});
                """),
                Footer(A("← Back to Board", href="/", role="button", cls="secondary")),
                style="max-width: 600px; width: 100%; margin: 0 auto;",
            ),
            cls="container",
        )
