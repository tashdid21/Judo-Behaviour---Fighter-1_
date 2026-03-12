import matplotlib.pyplot as plt
import numpy as np

behaviors = [
    "left_leg", "stepping_foward", "stepping_backwards",
    "right_leg", "leg_inside", "leg_outside", "reset", "posture_lost",
]
counts = [49, 47, 40, 39, 9, 3, 3, 1]

COLOURS = ["#4e9af1", "#f16b4e", "#4ef17a", "#f1c44e",
           "#c44ef1", "#4ef1e8", "#f14e8b", "#a0a0a0"]
x = __import__('numpy').arange(len(behaviors))

x = np.arange(len(behaviors))
fig, ax = plt.subplots(figsize=(14, 7))
fig.patch.set_facecolor("#0f1117")
ax.set_facecolor("#0f1117")
bars = ax.bar(x, counts, width=0.6, color=COLOURS,
              edgecolor="white", linewidth=0.4, zorder=3)
for bar, count in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+0.4, str(count),
            ha="center", va="bottom", fontsize=12, fontweight="bold", color="white")
ax.set_xticks(x)
ax.set_xticklabels(behaviors, rotation=25, ha="right",
                   fontsize=11, color="white")
ax.set_yticks(range(0, max(counts)+6, 5))
ax.set_yticklabels(range(0, max(counts)+6, 5), fontsize=10, color="#aaaaaa")
ax.set_xlabel("Behaviour", fontsize=13, labelpad=10, color="white")
ax.set_ylabel("Number of Occurrences", fontsize=13, labelpad=10, color="white")
ax.set_title("Behaviour Frequency — Fighter 1 (Fukumoto)\nFukumoto vs Chinone · Round 1 · All Japan 2022",
             fontsize=15, fontweight="bold", color="white", pad=16)
ax.yaxis.grid(True, color="#333333", linewidth=0.7, zorder=0)
ax.set_axisbelow(True)
for spine in ax.spines.values():
    spine.set_edgecolor("#444444")
ax.tick_params(axis="both", colors="#aaaaaa", length=0)
plt.tight_layout()
plt.savefig("judo_behavior_chart.png", dpi=150,
            bbox_inches="tight", facecolor=fig.get_facecolor())
plt.show()
print("Chart saved as judo_behavior_chart.png")
