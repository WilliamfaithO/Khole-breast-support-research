"""Build figures/fig_load_path_model.png from the load-path model."""
import pathlib, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from bra_model.model import load_path, DLF, P_CAPILLARY_KPA as CAP, P_DAMAGE_REF_KPA as DMG

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9, "xtick.labelsize": 8,
                     "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titlelocation": "left", "figure.dpi": 100})
GREY, BLUE1, BLUE2, ORANGE = "#9a9a9a", "#7f9fbf", "#2f5f95", "#d95f02"


def refs(ax, x_text, labels=True):
    ax.axhline(CAP, ls="--", color="0.35", lw=1)
    ax.axhline(DMG, ls=":", color="0.35", lw=1)
    if labels:
        ax.text(x_text, CAP - 0.75, "capillary closing, about 4.3 kPa", ha="right", fontsize=8, color="0.3")
        ax.text(x_text, DMG + 0.25, "tissue-damage reference, 9 kPa", ha="right", fontsize=8, color="0.3")


fig, axs = plt.subplots(1, 3, figsize=(15, 4.8), gridspec_kw=dict(width_ratios=[1.25, 1, 1.1], wspace=0.32))

# (a) shoulder pressure against breast volume
ax = axs[0]
V = np.linspace(200, 2200, 200)
designs = [("0.8 cm fashion strap, band carries 30%", 0.8, 0.30, GREY, 1.6),
           ("2.5 cm standard strap, band carries 50%", 2.5, 0.50, BLUE1, 1.6),
           ("4.5 cm wide strap, band carries 50%", 4.5, 0.50, BLUE2, 1.6),
           ("2.5 cm strap, band carries 85%", 2.5, 0.85, ORANGE, 2.6)]
for lab, sw, bs, c, lw in designs:
    p = [load_path(v, 100, strap_width_cm=sw, band_share_target=bs).strap_pressure_kpa for v in V]
    ax.plot(V, p, color=c, lw=lw, label=lab)
refs(ax, 2190, labels=False)
ax.axvspan(1200, 2200, color="#fde0c5", alpha=0.5, zorder=0)
ax.text(1700, 0.5, "hypertrophic (over 1200 mL)", ha="center", fontsize=8, color="#a04000")
ax.set(xlabel="Breast volume per side (mL)", ylabel="Shoulder pressure under strap, standing (kPa)", ylim=(0, 17), xlim=(200, 2200))
ax.set_title("A band that carries the load protects the shoulder")
ax.legend(loc="upper left", frameon=False)
ax.text(-0.09, 1.04, "a", transform=ax.transAxes, fontweight="bold", fontsize=12)

# (b) same band tension through different contact widths
ax = axs[1]
ref = load_path(1200, 105, dlf=DLF["running_high_support"], band_share_target=0.85)
R = 1.05 / (2 * np.pi)
w = np.linspace(0.35, 6, 300)
ax.plot(w, ref.band_tension_n / (R * w / 100) / 1e3, color=ORANGE, lw=2.2)
for lab, ww, dx, dy in [("wire channel 0.6 cm", 0.6, 10, 4), ("elastic hem 1 cm", 1.0, 10, 4), ("band 2.5 cm", 2.5, 6, 10), ("band 5 cm", 5.0, -30, 14)]:
    pv = ref.band_tension_n / (R * ww / 100) / 1e3
    ax.plot(ww, pv, "o", color="k", ms=5)
    ax.annotate(f"{lab}: {pv:.1f} kPa", (ww, pv), xytext=(dx, dy), textcoords="offset points", fontsize=8)
refs(ax, 6.2)
ax.set(xlabel="Width of the part pressing on skin (cm)", ylabel="Skin pressure (kPa)", ylim=(0, 17), xlim=(0, 6.3))
ax.set_title("Same band tension, narrower contact digs in")
ax.text(-0.11, 1.04, "b", transform=ax.transAxes, fontweight="bold", fontsize=12)

# (c) what a loose band does to the shoulders
ax = axs[2]
T = np.linspace(0.5, 14, 300)
for vol, c in [(700, BLUE1), (1200, BLUE2), (2000, ORANGE)]:
    p = [load_path(vol, 105, band_tension_n=t, strap_width_cm=2.5).strap_pressure_kpa for t in T]
    ax.plot(T, p, color=c, lw=2)
    treq = load_path(vol, 105).band_tension_required_n
    ax.plot([treq], [load_path(vol, 105, band_tension_n=treq).strap_pressure_kpa], "o", color=c, ms=6, mfc="white", mew=1.6)
    ax.text(13.9, p[-1] + (-0.62 if vol == 700 else 0.25), f"{vol} mL per side", color=c, fontsize=8, ha="right")
refs(ax, 13.9, labels=False)
ax.set(xlabel="Tension the band actually applies (N)", ylabel="Shoulder pressure under a 2.5 cm strap (kPa)", ylim=(0, 17), xlim=(0, 14))
ax.set_title("A loose band sends the weight to the shoulders")
ax.text(13.9, 15.6, "open circle: band just tight\nenough to carry 85% of the load", ha="right", fontsize=8, color="0.3")
ax.text(-0.11, 1.04, "c", transform=ax.transAxes, fontweight="bold", fontsize=12)

out = ROOT / "figures" / "fig_load_path_model.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
print("saved", out)
