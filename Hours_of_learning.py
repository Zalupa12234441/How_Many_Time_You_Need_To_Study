import numpy as np
import matplotlib.pyplot as plt

levels = {
    "Junior":          1200,
    "Strong Middle":   3500,
    "Senior":          7000,
    "Top Python":     10000
}

daily_hours = np.arange(1.0, 16.5, 0.5)

fig, ax = plt.subplots(figsize=(14, 8))

x = np.arange(len(daily_hours[::2]))
width = 0.18
colors = ['#2ecc71', '#3498db', '#9b59b6', '#e74c3c']

for i, (name, target) in enumerate(levels.items()):
    days = np.ceil(target / daily_hours[::2])
    ax.bar(x + i*width, days, width, label=f"{name} ({target:,}h)", 
           color=colors[i], alpha=0.9, edgecolor='white')

ax.set_title("Days to Reach Python Career Levels\nby Daily Focused Hours", fontsize=15, pad=15)
ax.set_xlabel("Hours per Day")
ax.set_ylabel("Days Required")
ax.set_xticks(x)
ax.set_xticklabels([f"{h:.1f}" for h in daily_hours[::2]], rotation=45)
ax.grid(axis='y', alpha=0.3, ls='--')
ax.legend(title="Milestone", bbox_to_anchor=(1.02, 1), loc='upper left')
ax.axvspan(5, 13, alpha=0.07, color='green', label='Realistic 3–7 h/day')

plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(14, 8))

years = np.linspace(0, 10, 200)
days_total = years * 365.25

for h in [1,2,3,4,5,6,7,8,10,12,14,16]:
    ax.plot(years, h * days_total, label=f"{h}h/day",
            lw=3 if h >= 5 else 1.5, alpha=1 if h >= 5 else 0.7)

for name, target in levels.items():
    ax.axhline(target, color='gray', ls='--', alpha=0.5)
    ax.text(9.3, target + 250, f"{name} ({target:,}h)", fontsize=9, alpha=0.85)

ax.set_title("Total Focused Hours Accumulated Over Time", fontsize=15, pad=15)
ax.set_xlabel("Years")
ax.set_ylabel("Cumulative Hours")
ax.grid(True, alpha=0.25)
ax.legend(title="Daily practice", bbox_to_anchor=(1.02, 1), loc='upper left')
ax.axvspan(3.5, 7, alpha=0.08, color='green', label='Typical mastery window')

plt.tight_layout()
plt.show()