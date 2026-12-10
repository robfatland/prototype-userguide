# Spectral irradiance (SPKIR, OCR-507): a practical user guide

*Unofficial. Part of [prototype-userguide](llms.txt). Every claim cites a source; official sources
take precedence. Worked examples come from real Slope Base delivered files (below) — check your own.*

**Impact ratings.** Not every issue matters equally. Each caveat below is tagged:

- **[HIGH]** — will mislead your analysis if ignored.
- **[MEDIUM]** — matters for some analyses; know it exists.
- **[LOW]** — a system or documentation defect worth **reporting to the data team**, but it does
  not stop you.


## What the instrument is

- **SPKIR** = a Sea-Bird (formerly Satlantic) **OCR-507** multispectral radiometer. It measures
  **downwelling sunlight** in **seven bands: 412, 443, 490, 510, 555, 620 and 683 nm**, each
  10–20 nm wide. [Interactive Oceans: Spectral Irradiance](https://interactiveoceans.washington.edu/instruments/spectral-irradiance-sensor/);
  [OOI instrument class SPKIR](https://oceanobservatories.org/instrument-class/spkir/)
- It rides the science pod on all three shallow profilers (Slope Base and Axial Base `SF01A`,
  Oregon Offshore `SF01B`). Slope Base designator: `RS01SBPS-SF01A-3D-SPKIRA101`, stream
  `spkir_data_record`. [Interactive Oceans](https://interactiveoceans.washington.edu/instruments/spectral-irradiance-sensor/)
- It measures **"vector" (planar) irradiance**: light falling on a horizontal surface, weighted by
  the cosine of its angle from vertical. [DPS 1341-00730](https://oceanobservatories.org/wp-content/uploads/2015/10/1341-00730_DATA_PRODUCT_SPEC_SPECTIR_OOI-1.pdf);
  [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- These are **apparent optical properties**: they depend on the sun, clouds and time of day as
  well as on the water. Night profiles carry no signal.
  [Interactive Oceans](https://interactiveoceans.washington.edu/instruments/spectral-irradiance-sensor/)
- Not the same as the **spectrophotometer** ([optaa](optaa.md)), which shines its own lamp
  through a water sample, or **PAR** ([par](par.md)), which measures one broad 400–700 nm band.


## The science variable

| You want | Variable | Product | Units |
|---|---|---|---|
| Downwelling spectral irradiance, 7 bands | `spkir_downwelling_vector` | SPECTIR_L1 | µW cm⁻² nm⁻¹ |

- 2-D: `(obs, spectra)`, with `spectra` = 0…6 in the order **412, 443, 490, 510, 555, 620,
  683 nm** (from the variable's own comment; the file has no wavelength array).
- L1 is a linear calibration of raw counts: `Ed = immersion × scale × (counts − dark_offset)`, per
  channel, from the factory calibration.
  [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- On the OOI **Data Explorer ERDDAP** (1-minute bins) the same data appear as separate variables
  `spectir_412nm` … `spectir_683nm` (dataset `ooi-rs01sbps-sf01a-3d-spkira101`). For full
  resolution use OOINET / M2M or the Gold Copy (see [data access](data-access.md)).


## What's in a delivered file

From real Slope Base files (Gold Copy THREDDS, `RS01SBPS-SF01A-3D-SPKIRA101-streamed-spkir_data_record`),
deployment 7: 4–7 Sep 2019 (profiling) and 4–7 Jul 2019 (profiler parked).

- **Science:** `spkir_downwelling_vector`.
- **Raw counts (L0):** `spkir_samples` (per channel); engineering: `internal_temperature`,
  `va_sense`, `vin_sense`, `frame_counter`, `timer`, `sample_delay`.
- **Co-located pressure:** `int_ctd_pressure`, `depth`.
- **QC:** `spkir_downwelling_vector_qartod_results` / `_executed` (per channel).
- **Time and bookkeeping:** `time` (use this), five other timestamps, `deployment`,
  `serial_number`, `instrument_id`. Only dimension besides `spectra` is `obs`; in xarray
  `ds = ds.swap_dims({"obs": "time"})`.
- **Sampling:** about **4 Hz, continuously** — all nine profiles, ascent and descent, **and** the
  time parked at the ~190 m platform (~1.1 million samples in 3 days).


## Shallow profiler specifics

*Background: [Shallow profiler operations](shallow-profiler.md).*

- **[HIGH] The stream is continuous, not profiles.** Cut it into profiles with the RCA profile
  index, and use the **ascent**. In the July 2019 example file the profiler was parked the whole
  time (a blow-down event): every sample sits at ~190 m in the dark.
- **[HIGH] Only daylight profiles carry light.** Select them by **local solar time** at the site,
  not by daily index (same rule as [PAR](par.md)).
- The profiler reached **~5 m** in the Sep 2019 example; check the shallowest depth of each profile
  before extrapolating to the surface.


## Darkness, offsets and negative values

- **[HIGH] Each channel has its own dark offset, and it can be negative.** Night-time values in the
  Sep 2019 example (median per channel, µW cm⁻² nm⁻¹):

  | 412 | 443 | 490 | 510 | 555 | 620 | 683 |
  |---|---|---|---|---|---|---|
  | +0.004 | −0.017 | +0.018 | +0.000 | −0.015 | −0.005 | −0.012 |

  So **57% of all values** in that file are negative. Before taking logarithms (for Kd), subtract
  each channel's own dark level (e.g. the median of night or deep values for that deployment)
  and drop values near it.
- **Where real light ends.** Daytime 490 nm in the Sep 2019 example falls from ~10.7 at 10–20 m to
  ~0.14 at 60–70 m and reaches the dark level (~0.02) by ~110 m. Below that the channel is noise.


## Reading the QC flags

- QARTOD runs only the **gross-range test**. Values below about **0.0025 µW cm⁻² nm⁻¹** fail.
- **[HIGH] The flag tracks each channel's dark offset, not data quality.** Fail rates in the Sep 2019
  example range from **0%** (490 nm, positive offset) to **97%** (620 and 683 nm, negative offsets).
  Every negative value fails; the 490 nm channel passes even in total darkness. Don't use the flag
  to find bad data or to find darkness: use solar time and the dark level instead.
- **[LOW — report to data team]** On the Data Explorer ERDDAP the `z` range for this dataset runs
  from −270 m to **+149 m** (above the sea surface), so a few records carry impossible depths.


## What science it is good for

- **Light attenuation, band by band.** The diffuse attenuation coefficient **Kd(λ)** is minus the
  slope of ln(Ed − dark) against depth over the part of the profile where that is straight. Kd
  depends mostly on the water and little on the sun, so it compares across days.
  [Ocean Optics Web Book](https://www.oceanopticsbook.info/)
- **What is absorbing the light.** Kd high in the blue (412, 443 nm) points to CDOM and pigments.
  Compare with the
  spectrophotometer's absorption ([optaa](optaa.md)) and the FLORT ([flort](flort.md)).
- **Euphotic depth and the light field for phytoplankton**, alongside [PAR](par.md); useful for
  explaining the depth of the deep chlorophyll maximum and for correcting daytime fluorescence
  quenching ([flort](flort.md)).
- **Satellite ocean-colour comparison.** Several bands (412, 443, 490, 555 nm) sit at standard
  ocean-colour satellite wavelengths, so profiles can be compared with satellite Kd products.


## Further reading

- Processing specification: [SPECTIR DPS 1341-00730](https://oceanobservatories.org/wp-content/uploads/2015/10/1341-00730_DATA_PRODUCT_SPEC_SPECTIR_OOI-1.pdf)
- Processing code and equations: [ION OPT functions](https://cwingard.github.io/ion-functions/api/opt_functions/)
- Data product page: [SPECTIR](https://oceanobservatories.org/data-product/SPECTIR/)
