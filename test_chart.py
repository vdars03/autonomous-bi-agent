from app.chart_generator import create_bar_chart

labels = [
    "A",
    "B",
    "C",
    "D",
    "E"
]

values = [
    120,
    300,
    180,
    90,
    240
]

create_bar_chart(
    labels,
    values,
    "test_chart.png"
)

print("Chart created")