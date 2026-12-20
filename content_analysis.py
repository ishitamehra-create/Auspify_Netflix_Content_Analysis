
# ==========================================
# AUSPIFY INTERNSHIP - TASK 2
# Content Type Analysis Dashboard
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# STEP 1: Load Cleaned Dataset
df = pd.read_csv("data/netflix_cleaned.csv")

print("\n========== DATASET INFORMATION ==========")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# STEP 2: Calculate Movies and TV Shows
print("\n========== CONTENT TYPE ANALYSIS ==========")

content_counts = df["type"].value_counts()

print(content_counts)

# Calculate total Movies and TV Shows
total_movies = content_counts["Movie"]
total_tv_shows = content_counts["TV Show"]

# Calculate total content
total_content = len(df)

print("\n========== CONTENT SUMMARY ==========")
print("Total Movies:", total_movies)
print("Total TV Shows:", total_tv_shows)
print("Total Netflix Content:", total_content)



# STEP 3: Calculate Content Percentages

movie_percentage = (total_movies / total_content) * 100

tv_show_percentage = (total_tv_shows / total_content) * 100

print("\n========== CONTENT PERCENTAGE ANALYSIS ==========")

print(f"Movies Percentage: {movie_percentage:.2f}%")
print(f"TV Shows Percentage: {tv_show_percentage:.2f}%")

print(f"Total Percentage: {movie_percentage + tv_show_percentage:.2f}%")




# STEP 4: Professional Content Distribution Visualizations

import os
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("outputs", exist_ok=True)

# Professional Color Palette
NAVY = "#172554"
TEAL = "#14B8A6"
CORAL = "#FB7185"
LIGHT_BG = "#F8FAFC"
TEXT_COLOR = "#1E293B"

sns.set_theme(style="white")

content_data = content_counts.reset_index()
content_data.columns = ["Content Type", "Count"]

# -------------------------------
# 1. PROFESSIONAL BAR CHART
# -------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

fig.patch.set_facecolor(LIGHT_BG)
ax.set_facecolor(LIGHT_BG)

bars = ax.bar(
    content_data["Content Type"],
    content_data["Count"],
    color=[TEAL, CORAL],
    width=0.55,
    edgecolor="white",
    linewidth=2
)

ax.set_title(
    "Netflix Content Distribution",
    fontsize=20,
    fontweight="bold",
    color=NAVY,
    pad=25
)

ax.set_xlabel(
    "Content Type",
    fontsize=12,
    fontweight="bold",
    color=TEXT_COLOR,
    labelpad=12
)

ax.set_ylabel(
    "Number of Titles",
    fontsize=12,
    fontweight="bold",
    color=TEXT_COLOR,
    labelpad=12
)

ax.set_ylim(0, max(content_data["Count"]) * 1.18)

# Value labels
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height + 100,
        f"{int(height):,}",
        ha="center",
        va="bottom",
        fontsize=13,
        fontweight="bold",
        color=NAVY
    )

# Clean chart appearance
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_color("#CBD5E1")

ax.tick_params(axis="both", labelsize=11, colors=TEXT_COLOR)
ax.yaxis.grid(True, linestyle="--", alpha=0.25)
ax.set_axisbelow(True)

plt.tight_layout()
plt.savefig(
    "outputs/content_distribution.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)
plt.show()
plt.close()


# -------------------------------
# 2. PROFESSIONAL DONUT CHART
# -------------------------------

fig, ax = plt.subplots(figsize=(9, 8))

fig.patch.set_facecolor(LIGHT_BG)
ax.set_facecolor(LIGHT_BG)

colors = [TEAL, CORAL]

wedges, texts, autotexts = ax.pie(
    content_data["Count"],
    labels=content_data["Content Type"],
    colors=colors,
    autopct="%1.2f%%",
    startangle=90,
    counterclock=False,
    pctdistance=0.78,
    labeldistance=1.12,
    wedgeprops={
        "width": 0.38,
        "edgecolor": LIGHT_BG,
        "linewidth": 4
    },
    textprops={
        "fontsize": 12,
        "fontweight": "bold",
        "color": TEXT_COLOR
    }
)

# Percentage labels
for autotext in autotexts:
    autotext.set_color("white")
    autotext.set_fontsize(12)
    autotext.set_fontweight("bold")

# Center text
ax.text(
    0, 0.10,
    f"{total_content:,}",
    ha="center",
    va="center",
    fontsize=27,
    fontweight="bold",
    color=NAVY
)

ax.text(
    0, -0.13,
    "TOTAL TITLES",
    ha="center",
    va="center",
    fontsize=10,
    fontweight="bold",
    color="#64748B"
)

ax.set_title(
    "Netflix Content Percentage Distribution",
    fontsize=18,
    fontweight="bold",
    color=NAVY,
    pad=25
)

plt.tight_layout()
plt.savefig(
    "outputs/content_percentage.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)
plt.show()
plt.close()

print("\n========== VISUALIZATION COMPLETED ==========")
print("Professional Bar Chart saved successfully.")
print("Professional Donut Chart saved successfully.")
