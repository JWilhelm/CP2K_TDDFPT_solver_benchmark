"""Run times of TDDFT for the uracil molecule before and after the pull request."""
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9})
BOX = dict(facecolor="white", edgecolor="none", pad=1)
VERSIONS = ((-0.2, "before", "#9a9a9a", "Before"), (0.2, "after", "#2a6fbb", "This pull request"))


def seconds(path, routine):
    """Total time of a routine from the timing report at the end of the output"""
    return float(re.search(rf"^ {routine} +\d+ +[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+ +([\d.]+)", open(path).read(), re.M).group(1))


def total(path):
    return seconds(path, "CP2K")


def solver_without_kernel(path):
    solver = "tddfpt_davidson_solver" if "/TDA/" in path else "ABBA_davidson_solver"
    return seconds(path, solver) - seconds(path, "fhxc_kernel")


def bars(ax, cases, time, title, top, major, minor, digits):
    for i, (path, _) in enumerate(cases):
        for shift, version, color, label in VERSIONS:
            s = time(path.format(version))
            ax.bar(i + shift, s, 0.36, color=color, label=label if i == 0 else None)
            converged = "TDDFPT run converged" in open(path.format(version)).read()
            text = f"{s:.{digits}f}" + ("" if converged else "\nNot converged")
            x, align = (i + shift, "center") if converged else (i + shift - 0.16, "left")
            ax.text(x, s + 0.015*top, text, ha=align, va="bottom", fontsize=8, bbox=BOX)
    ax.set_xticks(range(len(cases)), [c[1] for c in cases])
    ax.set_title(title, fontsize=9, loc="left")
    ax.set_ylim(0, top)
    ax.yaxis.set_major_locator(MultipleLocator(major))
    ax.yaxis.set_minor_locator(MultipleLocator(minor))
    ax.set_axisbelow(True)
    ax.grid(True, color="0.85", linewidth=0.5)
    ax.grid(True, which="minor", axis="y", color="0.93", linewidth=0.4)


everything = [("uracil_all_excitations/TDA/{}.out", "TDA"), ("uracil_all_excitations/ABBA/{}.out", "Full TDDFT")]
hundred = [(f"uracil_100_excitations/{m}/{{}}_{n}_nodes.out", f"{name}\n{n} node{'s' if n > 1 else ''}")
           for m, name in (("TDA", "TDA"), ("ABBA", "Full TDDFT")) for n in (1, 4)]
fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.2), gridspec_kw=dict(width_ratios=(1, 1.55, 1.55)))
bars(axes[0], everything, total, "(a) PBE, all 315 excitations", 3000, 500, 100, 0)
bars(axes[1], hundred, total, "(b) PBE0, 100 excitations", 300, 50, 10, 0)
bars(axes[2], hundred, solver_without_kernel, "(c) As (b), minus time of the grid kernel", 25, 5, 1, 1)
axes[0].set_ylabel("Run time (s)")
axes[1].legend(loc="upper left", ncols=2, fontsize=8, frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1)
fig.tight_layout()
fig.savefig("uracil.png", dpi=300)
