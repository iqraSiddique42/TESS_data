import warnings
warnings.filterwarnings("ignore", message=".*tpfmodel submodule.*")

import lightkurve as lk

tic = "TIC 307210830"

# pick a specific product to avoid the "123 files" warning
sr = lk.search_lightcurve(tic, mission="TESS", author="SPOC", sector=29)
print(sr)

lc = sr.download().remove_nans().remove_outliers(sigma=5)

ax = lc.plot()
ax.figure.savefig("tess_sector29.png", dpi=200, bbox_inches="tight")
print("Saved: tess_sector29.png")
