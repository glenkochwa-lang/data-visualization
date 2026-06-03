import matplotlib.pyplot as plt

math_scores = [45, 50, 52, 55, 58, 60, 62, 64, 65, 67, 70, 120, 130]

plt.boxplot(
    math_scores,
    flierprops=dict(
        marker='o',
        markerfacecolor='red',
        markersize=8
    )
)

plt.title("Styled Outliers in Box Plot")
plt.ylabel("Scores")

plt.show()