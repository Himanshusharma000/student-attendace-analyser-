"""Create a portfolio-ready attendance report image from the committed sample CSV."""
from pathlib import Path
import matplotlib.pyplot as plt
from attendance_analyzer import load_attendance, attendance_percentage

ROOT = Path(__file__).parent
OUT = ROOT / "docs" / "screenshots" / "student-attendance-report.png"

def main():
    records = load_attendance(ROOT / "attendance.csv")
    names = sorted(records)
    percentages = [attendance_percentage(records[n]["present"], records[n]["classes"]) for n in names]
    below = [n for n, pct in zip(names, percentages) if pct < 75]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig = plt.figure(figsize=(6.95, 4.9), dpi=144, facecolor="#f3f6fb")
    fig.text(.055, .94, "HIMANSHU SHARMA  /  PROJECT PORTFOLIO", fontsize=7, weight="bold", color="#52657d")
    fig.text(.055, .885, "Student Attendance Analyser", fontsize=20, weight="bold", color="#172b4d")
    fig.text(.055, .845, "CSV ingestion · percentage calculation · configurable threshold alerts", fontsize=8, color="#60738d")
    cards = [("STUDENTS", str(len(records))), ("CLASS RECORDS", str(sum(r["classes"] for r in records.values()))), ("BELOW 75%", str(len(below))), ("HIGHEST ATTENDANCE", f"{max(percentages):.0f}%")]
    for i, (label, value) in enumerate(cards):
        x = .055 + i * .23
        fig.text(x, .765, label, fontsize=6.5, weight="bold", color="#73839a")
        fig.text(x, .715, value, fontsize=15, weight="bold", color="#19385f")
    ax = fig.add_axes([.16, .24, .72, .40], facecolor="white")
    colors = ["#d97745" if pct < 75 else "#4d8fcf" for pct in percentages]
    bars = ax.barh(names, percentages, color=colors, height=.55)
    ax.set_xlim(0, 110); ax.set_xticks([0,25,50,75,100]); ax.set_xlabel("Attendance percentage", fontsize=7, color="#60738d")
    ax.axvline(75, color="#d97745", linestyle="--", linewidth=1.4, label="75% threshold")
    ax.set_title("Attendance by student", loc="left", fontsize=9, weight="bold", color="#203653", pad=10)
    ax.tick_params(axis="both", labelsize=7); ax.grid(axis="x", alpha=.15); ax.spines[["top","right","left"]].set_visible(False)
    for bar, pct in zip(bars, percentages):
        ax.text(pct+1.5, bar.get_y()+bar.get_height()/2, f"{pct:.0f}%", va="center", fontsize=7, color="#344b67")
    fig.text(.055, .13, "Sample data: 4 students · 16 attendance rows · Kabir is below the 75% threshold at 50%.", fontsize=7, color="#344b67")
    fig.text(.055, .075, "Demonstration CSV only. Not connected to a university attendance system or official student records.", fontsize=6.5, color="#7a8798")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=144, facecolor=fig.get_facecolor(), bbox_inches="tight", pad_inches=.18)
    plt.close(fig)
    print(f"Created {OUT}")

if __name__ == "__main__":
    main()
