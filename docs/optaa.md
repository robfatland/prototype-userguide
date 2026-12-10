# Spectrophotometer (OPTAA, ac-s): a practical user guide

*Unofficial. Part of [prototype-userguide](llms.txt). Every claim cites a source; official sources
take precedence. Worked examples come from real Slope Base delivered files (below) — check your own.*

**Impact ratings.** Not every issue matters equally. Each caveat below is tagged:

- **[HIGH]** — will mislead your analysis if ignored.
- **[MEDIUM]** — matters for some analyses; know it exists.
- **[LOW]** — a system or documentation defect worth **reporting to the data team**, but it does
  not stop you.


## Which instrument is "the spectrophotometer"?

- On the shallow profiler, **"the spectrophotometer" means the OPTAA**: a Sea-Bird (formerly WET Labs)
  **ac-s** that measures spectral **absorption (a)** and **beam attenuation (c)** of seawater.
  OOI's own class name for it is "Spectrophotometer".
  [OOI instrument class OPTAA](https://oceanobservatories.org/instrument-class/optaa/);
  [Interactive Oceans: Optical Attenuation and Absorption](https://interactiveoceans.washington.edu/instruments/optical-attenuation/)
- **Not to be confused with** three other shallow-profiler sensors that also use light:
  the nitrate sensor (SUNA, a UV absorption spectrum — see [nitrate](nitrate.md)), the pH and pCO₂
  sensors (SAMI, colorimetric dye — see [pH](ph.md), [pCO₂](pco2.md)), and the spectral irradiance
  radiometer (SPKIR, measures sunlight — see [spkir](spkir.md)).
- Slope Base designator: `RS01SBPS-SF01A-3B-OPTAAD101`, stream `optaa_sample`. The same instrument
  type rides the Axial Base and Oregon Offshore shallow profilers.
  [Interactive Oceans](https://interactiveoceans.washington.edu/instruments/optical-attenuation/)


## What it measures

- Water is pumped through two 25 cm flow tubes. One (non-reflecting) measures **attenuation c**:
  light lost to absorption **plus** scattering. The other (reflecting) measures **absorption a**.
  About 75–90 wavelength channels, roughly 400–740 nm, ~4 nm apart.
  [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- Both products have **pure seawater removed**: they describe everything *in* the water
  (particles + dissolved matter). Units m⁻¹. [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- Scattering is the difference: **b = c − a** (same wavelength). This is total scattering, not the
  backscatter the FLORT measures ([flort](flort.md)).
- These are **inherent optical properties**: they depend only on what is in the water, not on
  sunlight, so day and night profiles are directly comparable (unlike [SPKIR](spkir.md) or [PAR](par.md)).
  [Ocean Optics Web Book](https://www.oceanopticsbook.info/)


## The two science variables

| You want | Variable | Product | Units |
|---|---|---|---|
| Absorption (particles + dissolved), scattering-corrected | `optical_absorption` | OPTABSN_L2 | m⁻¹ |
| Beam attenuation (particles + dissolved) | `beam_attenuation` | OPTATTN_L2 | m⁻¹ |

- Both are 2-D: `(obs, wavelength)`. The wavelengths are in **`wavelength_a`** (for absorption)
  and **`wavelength_c`** (for attenuation) — **two different arrays**, offset by a few nm.
- Processing (L2): raw signal/reference counts → internal-temperature correction → **temperature
  and salinity correction from the co-located CTD** → for absorption, the **proportional scattering
  correction** (reference wavelength 715 nm).
  [DPS 1341-00690](https://oceanobservatories.org/wp-content/uploads/2023/09/1341-00690_Data_Product_SPEC_OPTATTN_OOI.pdf);
  [DPS 1341-00700](https://oceanobservatories.org/wp-content/uploads/2023/09/1341-00700_Data_Product_SPEC_OPTABSN_OOI.pdf);
  [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- **[HIGH] Absorption near 715 nm is zero by construction.** The scattering correction assumes
  particles and dissolved matter absorb nothing at 715 nm and forces it there. In the example files
  the median absorption at 715 nm is exactly 0.0000. Don't read it as a measurement.
- **[MEDIUM] Particles and dissolved matter are not separated.** The shallow-profiler unit
  measures whole water, so absorption at 440 nm mixes phytoplankton, detritus and CDOM.


## What's in a delivered file

From real Slope Base files (Gold Copy THREDDS, `RS01SBPS-SF01A-3B-OPTAAD101-streamed-optaa_sample`):
deployment 7 (1–3 Aug 2019), deployment 11 (2–4 Aug 2024), deployment 14 (14–15 Aug 2026).

- **Science:** `optical_absorption`, `beam_attenuation`, plus `wavelength_a`, `wavelength_c`,
  `num_wavelengths`.
- **Raw counts (L0):** `a_signal_counts`, `a_reference_counts`, `c_signal_counts`,
  `c_reference_counts` (all per wavelength) and their `*_dark_counts`; `internal_temp_raw`,
  `external_temp_raw`, `pressure_counts`.
- **Co-located CTD:** `sea_water_temperature`, `sea_water_practical_salinity`, `int_ctd_pressure`,
  `depth`.
- **QC:** `optical_absorption_qartod_results` / `_executed` and the same for `beam_attenuation`.
- **Time and bookkeeping:** `time` (use this), five other timestamps, `deployment`, `serial_number`.
  The only record dimension is `obs`; in xarray `ds = ds.swap_dims({"obs": "time"})`.
- **[HIGH] The number of wavelengths changes between deployments:** 86 (2019), 77 (2024), 90 (2026)
  in the example files, with different centre wavelengths. Never index channels by position across
  deployments; match on `wavelength_a` / `wavelength_c` values, or interpolate to a common grid.
- Size: about **245 MB per day** of delivered data (2026 example).


## When it samples (shallow profiler)

*Background: [Shallow profiler operations](shallow-profiler.md).*

- **[HIGH] Only two profiles a day: the ascents of #4 and #9.** In every example file the ac-s
  records two ~63-minute bursts per day, about **07:22–08:25 UTC** and **20:42–21:45 UTC**, at
  4 Hz (~13,900 spectra per burst), climbing at 0.044 m/s. Those are the ascents of the midnight
  (#4) and post-noon (#9) profiles. The other seven profiles have no ac-s data.
- **[HIGH] The top ~15–25 m is missing.** The burst ends at **~24–28 m**, while the profiler keeps
  rising. On 1 Aug 2019 the ac-s stopped at 24 m at 21:45 UTC; the CTD on the same ascent reached
  9 m at 21:50 UTC (verified against the CTD on the OOI ERDDAP). Mixed-layer and surface-bloom
  work needs another sensor for the top of the profile (FLORT, [flort](flort.md)).
- **[HIGH] Bursts continue when the profiler is parked.** In the Aug 2024 example the profiler was
  not profiling and every burst sat at **191–193 m** with no depth change. Check that depth spans
  the water column before treating a burst as a profile.
- To match bursts to profiles, use the RCA profile index (see [shallow-profiler](shallow-profiler.md)).


## Reading the QC flags

- **QARTOD runs only the gross-range test** on both variables (`tests_executed = gross_range_test`).
  Summary values: 1 pass, 2 not evaluated, 3 suspect, 4 fail, 9 missing.
- **[HIGH] A pass does not mean the values are right.** In the 2026 example, 100% of
  `beam_attenuation` passed, yet the values are implausible (next section). The gross-range limits
  are too wide to catch a bad calibration or a degraded deployment.
- Small negative absorption (5–8% of values in the examples, mostly at red wavelengths where
  absorption is near zero) is noise around zero, not a defect.


## What to distrust

**[HIGH] Absolute levels vary hugely between deployments.** Median spectra at ~190 m and near the
top of the profile in the three example files:

| Deployment | c(440) deep → top (m⁻¹) | a(440) deep → top (m⁻¹) | Plausible? |
|---|---|---|---|
| 7 (Aug 2019) | 0.12 → 0.25 | 0.14 → 0.11 | yes: open-ocean range |
| 11 (Aug 2024, parked) | 22.7 (no profile) | 7.1 | no |
| 14 (Aug 2026) | 6.6 → 6.7 | 0.39 → 0.42 | no: offset, almost no depth structure |

The 2019 deployment shows what offshore water looks like: about 0.1 m⁻¹ at 190 m, rising toward the
surface. Values of several m⁻¹ with no depth structure point to a calibration, lamp or fouling problem, not to the ocean. Before using a
deployment, compare its deep (~190 m) values with other deployments and check that the upper ocean
shows more attenuation than the deep. Low `a_reference_counts` are a warning sign: the curated
Zenodo product drops spectra whose reference counts are all below 500 and notes the older
incandescent lamps (before 2023) degraded.
[Zenodo 21402584](https://doi.org/10.5281/zenodo.21402584)

**[HIGH] Drift and fouling.** The ac-s is very sensitive and normally deployed for short periods.
OOI's subject-matter review of a 2015 Endurance deployment found no noticeable drift over 1.5 months,
but warned that one short test is not representative.
[OOI SME evaluation](https://oceanobservatories.org/2016/07/successful-sme-evaluation-spectrophotometer-optaa/)
The curated Zenodo product is **not** drift-corrected; a separate drift-corrected variant is valid
for **relative** analyses only. [Zenodo 21402584](https://doi.org/10.5281/zenodo.21402584);
[Zenodo 21812662](https://doi.org/10.5281/zenodo.21812662)

**[MEDIUM] The spectral edges are noisy.** Reference counts are lowest at the blue end (e.g. ~1,300
at 401 nm vs ~10,000 mid-spectrum in 2019; ~280 at 398 nm in 2024). The curated product keeps only
405–730 nm. [Zenodo 21402584](https://doi.org/10.5281/zenodo.21402584)

**[MEDIUM] The correction depends on the CTD.** Temperature and salinity corrections use the
co-located CTD; if the CTD is bad (see [ctd](ctd.md)) the spectra inherit it.

**[LOW — report to data team] No OPTAA on Data Explorer ERDDAP for Slope Base.** A search of the
OOI ERDDAP for the Slope Base science pod lists nine instruments and no OPTAA (Dec 2026). Use
OOINET / M2M, the Gold Copy THREDDS, or the curated Zenodo record (see [data access](data-access.md)).


## What science it is good for

All of these use the ac-s on its #4/#9 ascents below ~25 m.

- **Particle load and particulate organic carbon (POC).** Particulate attenuation in the red tracks
  particle concentration; OOI's review used POC ≈ 380 × c_p(650) and matched it against FLORT
  backscatter. [OOI SME evaluation](https://oceanobservatories.org/2016/07/successful-sme-evaluation-spectrophotometer-optaa/)
- **Particle size.** The spectral slope of particulate attenuation is steeper for smaller particles.
  (Boss, Twardowski & Herring 2001, *Appl. Opt.* 40, 4885.)
- **Phytoplankton biomass without fluorescence artefacts.** The red absorption peak near 676 nm
  above a baseline ("line height") estimates chlorophyll independently of the fluorometer, so it is
  not affected by daytime quenching. (Roesler & Barnard 2013, *Methods in Oceanography* 7, 79.)
  OOI's review also cross-checked ac-s chlorophyll against the FLORT.
  [OOI SME evaluation](https://oceanobservatories.org/2016/07/successful-sme-evaluation-spectrophotometer-optaa/)
- **Coloured dissolved matter, roughly.** Blue absorption (e.g. 440 nm) is dominated by CDOM in
  many waters, but here it is mixed with particle absorption (see above).
- **Scattering vs absorption.** b = c − a separates particles that scatter (minerals, detritus)
  from material that absorbs (pigments, CDOM).
- **Cross-checks with other sensors:** a(676) vs FLORT chlorophyll; c_p vs FLORT backscatter;
  blue absorption vs FLORT FDOM. Disagreement is often the interesting result.


## Ready-made products and tools

- **NSF-OOI Binned Spectral Absorption and Attenuation, 2014–2026** (Ian Black, Christopher
  Wingard): includes `RCA-OR-SLOPE-PROFILER`, `RCA-AXIAL-PROFILER` and `CE-OR-OFFSHORE-PROFILER`
  zips. Upward profiles only, 1 m bins, interpolated to 1 nm from 405–730 nm; variables `a_pg`,
  `c_pg`, `a_pg_baseline`, `a_pg_proportional` (scattering-corrected at 730 nm) with `*_mad`
  spread. Poor deployments excluded; **not** drift-corrected.
  [Zenodo 21402584](https://doi.org/10.5281/zenodo.21402584); see also [datasets](datasets.md).
- **acspype**, an open-source Python package for ac-s acquisition and processing (used for the
  curated product): [GitHub](https://github.com/IanTBlack/acspype);
  [Oceanography article](https://tos.org/oceanography/article/acspype-an-open-source-python-package-for-ac-s-data-acquisition-and-processing)


## Further reading

- Processing specifications: [OPTATTN DPS 1341-00690](https://oceanobservatories.org/wp-content/uploads/2023/09/1341-00690_Data_Product_SPEC_OPTATTN_OOI.pdf),
  [OPTABSN DPS 1341-00700](https://oceanobservatories.org/wp-content/uploads/2023/09/1341-00700_Data_Product_SPEC_OPTABSN_OOI.pdf)
- Processing code and equations: [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- OOI Biogeochemical Sensor Data Best Practices & User Guide (general BGC QC and drift guidance):
  [PDF](https://oceanobservatories.org/wp-content/uploads/2025/07/OOI-Biogeochemical-Sensor-Data-Best-Practices-and-User-Guide-Version-1.1.1-with-July-dated-GOOS-Endorsement-Certificate-on-p2-Updated-DOI.pdf)
