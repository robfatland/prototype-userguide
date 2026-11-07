# Zenodo nsf-ooi community: published OOI-derived datasets and software

*Unofficial. Part of [prototype-userguide](llms.txt). Generated 2026-11-07 from the public Zenodo API (community `nsf-ooi`) plus a curation file; official sources take precedence. Summaries are AI-assisted and drawn from each record's Zenodo description and attached documentation.*

**28 records** in the community on 2026-11-07; 28 are curated below and 0 are not yet curated. Community: https://zenodo.org/communities/nsf-ooi

## How to use this page

- Use it to answer **"is there already a published dataset, code, or guide for X?"** and to point a user to a DOI. Do not invent file names or variable names: only what is stated here or in the linked record.
- **Shallow-profiler relevance** is rated `direct` (contains or serves RCA shallow-profiler data or platform information), `related` (same region, same array, or a useful method or validation source) or `none`. Start with the `direct` records below.
- **Documentation** lines say what a record carries (README, methods report, variable dictionary, example code, or only the Zenodo description) so a reader knows what to expect before downloading.
- Caveats carry impact ratings like the rest of this guide: **[HIGH]** will mislead an analysis if ignored; **[MEDIUM]** matters for some analyses; **[LOW]** is a minor defect.

## Start here for the shallow profilers (RCA)

- **Human-labeled Mixed Layer Depth (MLD) training set — OOI RCA shallow profilers (Slope Base, Oregon Offshore, Axial Base)** (https://doi.org/10.5281/zenodo.23650419): Labels for the three RCA shallow profilers (Slope Base, Oregon Offshore, Axial Base).
- **NSF-OOI Native Resolution Conductivity and Temperature, 2014-2026** (https://doi.org/10.5281/zenodo.22884182): Includes RS01SBPS-CT (Slope Base), RS03AXPS-CT (Axial Base) and CE04OSPS-CT (Oregon Offshore) zips for the shallow profilers, plus the deep profilers (RS01SBPD, RS03AXPD, CE04OSPD).
- **NSF-OOI Binned Fluorometric Chlorophyll-a, FDOM, and Backscatter, 2014-2026** (https://doi.org/10.5281/zenodo.22883844): Includes RS01SBPS-FL (Slope Base), RS03AXPS-FL (Axial Base) and CE04OSPS-FL (Oregon Offshore) zips for the shallow profilers.
- **NSF-OOI Binned Spectral Absorption and Attenuation, 2014-2026** (https://doi.org/10.5281/zenodo.21402584): Includes RCA-OR-SLOPE-PROFILER, RCA-AXIAL-PROFILER and CE-OR-OFFSHORE-PROFILER zips (profiling-platform ac-s at Slope Base, Axial Base and Oregon Offshore).
- **Parsing NMEA raw Nortek 500 Signature Data: An Example from the NSF Ocean Observatory Initiative (OOI) Regional Cable Array (RCA) Sites** (https://doi.org/10.5281/zenodo.14532453): Raw data of the 5-beam Nortek Signature 500 ADCP on the shallow-profiler 200 m platforms; raw data URLs are given for Slope Base (RS01SBPS/PC01A/VADCPB101) and Axial Base (RS03AXPS/PC03A/VADCPB301).
- **OOI Biogeochemical Sensor Data Best Practices and User Guide** (https://doi.org/10.25607/OBP-1865.2): Covers the sensors on the shallow profilers: oxygen optodes and SBE 43, SUNA/ISUS nitrate, SAMI-pH, SAMI-CO2, and the fluorometer/backscatter family.

## Shallow-profiler derived products

### Human-labeled Mixed Layer Depth (MLD) training set — OOI RCA shallow profilers (Slope Base, Oregon Offshore, Axial Base)

- DOI: https://doi.org/10.5281/zenodo.23650419 ; Zenodo record: https://zenodo.org/records/23650419
- Contributors: Rob Fatland (University of Washington)
- Published: 2026-10-25 ; type: Dataset ; license: cc-by-4.0
- Size: 1.1 MB in 8 file(s) ; documentation-like files: README.md, METHODS.md
- Documentation: README.md (data dictionary, sampling summary, UTC note, versioning) and METHODS.md (premise, sampling rationale, annotator caveat, profile-index provenance, code pointers).
- Shallow-profiler relevance: **direct**. Labels for the three RCA shallow profilers (Slope Base, Oregon Offshore, Axial Base).

One person's visual call of the mixed layer depth (or an explicit 'no MLD' or 'no usable data') on individual temperature, salinity and dissolved-oxygen profiles from the three RCA shallow profilers, sampled in 5-day blocks (about 1 profile in 45). Intended as training data for a 1-D CNN; the record holds the hand-built labels and profile-index slices (GPI to UTC start/peak/end), not the model.

- [MEDIUM] Single labeler; labels are one person's judgment. See METHODS.md.

## Shallow-profiler platform instruments

### Parsing NMEA raw Nortek 500 Signature Data: An Example from the NSF Ocean Observatory Initiative (OOI) Regional Cable Array (RCA) Sites

- DOI: https://doi.org/10.5281/zenodo.14532453 ; Zenodo record: https://zenodo.org/records/14532453
- Contributors: George Voulgaris (University of South Carolina)
- Published: 2024-12-19 ; type: Software ; license: cc-by-4.0
- Size: 468.5 MB in 11 file(s) ; documentation-like files: parsePNORC1.m, parsePNORS1I1.m, examplePNORS1I1.m, examplePNORC1.asv, examplePNORC1.m, Parsing_Nortek_Signature_NMEA_Data.pdf
- Documentation: A 14-page report with the NMEA format, data layout, MATLAB usage examples and output-variable lists, plus example scripts, sample raw files and sample parsed .mat files.
- Shallow-profiler relevance: **direct**. Raw data of the 5-beam Nortek Signature 500 ADCP on the shallow-profiler 200 m platforms; raw data URLs are given for Slope Base (RS01SBPS/PC01A/VADCPB101) and Axial Base (RS03AXPS/PC03A/VADCPB301).

MATLAB functions and scripts that parse the raw NMEA (Nortek type 101) data of the 5-beam Nortek Signature 500 AD2CP systems on the RCA shallow-profiler platforms into MAT files: auxiliary time series (pressure, temperature, heading, pitch, roll) and, per beam, radial velocity, coherence and acoustic intensity for the vertical 5th beam and the four slanted beams. The instrument samples every 4 seconds; data arrive as 24-hour files. The Nortek units replaced the earlier Teledyne 600 kHz 5-beam systems in summer 2024. Raw data start 2024-08-12.

- [MEDIUM] The parser only reads the data: radial (beam) velocities are not transformed to instrument (XYZ) or earth (ENU) coordinates.
- [LOW] Parsing one 24-hour file takes about 10 to 12 minutes in MATLAB.
- [LOW] The description says 'two' shallow-profiler sites but names three; the report lists raw-data locations for Slope Base and Axial Base only.

## Physical oceanography

### NSF-OOI Native Resolution Conductivity and Temperature, 2014-2026

- DOI: https://doi.org/10.5281/zenodo.22884182 ; Zenodo record: https://zenodo.org/records/22884182
- Contributors: Ian Black (Oregon State University); Christopher Wingard (Oregon State University)
- Published: 2026-09-22 ; type: Dataset ; license: cc-by-4.0
- Size: 29.6 GB in 63 file(s) ; documentation-like files: dataset_attributes.yaml
- Documentation: Long description (processing, file naming with an example, warnings, notes on surface and global moorings) plus dataset_attributes.yaml with CF variable definitions, units and valid ranges, and a curator contact.
- Shallow-profiler relevance: **direct**. Includes RS01SBPS-CT (Slope Base), RS03AXPS-CT (Axial Base) and CE04OSPS-CT (Oregon Offshore) zips for the shallow profilers, plus the deep profilers (RS01SBPD, RS03AXPD, CE04OSPD).

Native-resolution conductivity, temperature and pressure from OOI CT-series instruments, April 2014 to August 2026, zipped per subsite (for example RS01SBPS-CT), one NetCDF per deployment, named with the full reference designator, deployment number, date range and version. Data failing QARTOD tests or human-in-the-loop annotations were removed. The GSW package was used to recalculate practical salinity, density and potential density. Gliders and rosette casts are not included.

- [MEDIUM] The curator states no advanced reprocessing was done and not every dataset was inspected; spikes, steps and trends remain.
- [MEDIUM] Depth is not calculated, and some pressure values are the nominal deployment depth. Where latitude/longitude were missing, an approximate array center was used in the GSW calculations.
- [LOW] Near-surface (about 1 m) CT data on surface moorings sit inside the METBKA gold-copy datasets, not here.

### OOI Global ADCP Data Regridded and Quality-Controlled

- DOI: https://doi.org/10.5281/zenodo.22676879 ; Zenodo record: https://zenodo.org/records/22676879
- Contributors: Andrew Reed (Woods Hole Oceanographic Institution)
- Published: 2026-09-10 ; type: Dataset ; license: cc-by-4.0
- Size: 6.6 GB in 9 file(s)
- Documentation: Full methods write-up inside the description: instrument and sampling configurations (ping counts and spacing), quality control following the Teledyne RDI QC model with stated pitch/roll thresholds, QARTOD, CF-1.11 alignment, drift/offset correction of the merged CTD, a link to the open-source processing package, and a related publication.
- Shallow-profiler relevance: **none**. Files are Global Array ADCPs only; no RCA shallow-profiler ADCP. For the shallow-profiler platform ADCP see record 14532453 (raw Nortek parsing).

Quality-controlled ADCP velocity profiles from the OOI Global Arrays, regridded to common depth bins, with temperature and practical salinity from the co-located CTD merged in (after drift and offset correction against ship CTDs). Nine NetCDF files, one per instrument (for example GI01SUMO, GA03FLMA, GP03FLMB). Global ADCPs are deployed at about 500 m, upward-looking. Processing code is the Python package at github.com/WHOIGit/ooicgsn-datasets (adcp folder). Related to Toole et al. (2023, J. Phys. Oceanogr.).

### Gridded Ocean Observatories Initiative Washington Offshore Profiler Mooring (CE09OSPM) Conductivity–Temperature–Depth (CTD) and dissolved oxygen data, 2014 – 2025

- DOI: https://doi.org/10.5281/zenodo.22116517 ; Zenodo record: https://zenodo.org/records/22116517
- Contributors: Craig Risien (Oregon State University); Russell Desiderio (Oregon State University); Jonathan Fram (Oregon State University) et al.
- Published: 2026-08-26 ; type: Dataset ; license: cc-by-4.0
- Size: 3.3 GB in 2 file(s)
- Documentation: Description covers instrument, location, raw-file conversion, calibration sources, processing toolbox and corrections, derived quantities, binning, averaging and the climatology method with references; cited by a data paper (Data in Brief).
- Shallow-profiler relevance: **none**. Washington Offshore Profiler Mooring (Endurance Array, McLane Moored Profiler), not an RCA shallow profiler.

4,004 gridded, daily averaged profiles of temperature, practical salinity, potential density and dissolved oxygen from the Washington Offshore Profiler Mooring (CE09OSPM, 46.8517 N, 124.982 W), October 2014 to September 2025, between about 35 and 510 m, from a McLane Moored Profiler. Processed with a MATLAB toolbox (thermal-lag, flow and sensor-time-constant corrections), binned to 0.5 dbar and averaged daily. Daily climatologies use a three-harmonic fit over January 2015 to December 2024. Two zips: processed NetCDF (40 MB) and raw data (3.5 GB).

### Shelfbreak Jet Transport from OOI Pioneer

- DOI: https://doi.org/10.5281/zenodo.10814048 ; Zenodo record: https://zenodo.org/records/10814048
- Contributors: Carolina Camargo
- Published: 2024-03-13 ; type: Dataset ; license: cc-by-4.0
- Size: 2.9 MB in 2 file(s) ; documentation-like files: READ_ME.txt
- Documentation: READ_ME.txt plus the description: method, column definitions with units, tide removal, the accompanying paper (Camargo et al. 2024, GRL).
- Shallow-profiler relevance: **none**. Coastal Pioneer Array (northwest Atlantic).

Hourly shelfbreak-jet transport (in Sverdrups) from the three central moorings of the OOI Coastal Pioneer Array: east velocity depth-integrated from 15 to 115 m, scaled by a 40 km jet width, with tides removed by harmonic analysis (UTide, 68 standard constituents except Sa and SSa). CSV columns: date and Qy (transport, Sv).

- [LOW — report to data owner] The README says to convert back to m2/s by dividing by 4.10^10. With a 40 km width and a 10^6 Sv factor the factor should be 4x10^-2 (transport in Sv = depth-integrated velocity x 0.04); verify before using.

### A Stitch in Time: Combining More than Two Decades of Mooring Data from the Central Oregon Shelf

- DOI: https://doi.org/10.5281/zenodo.7582475 ; Zenodo record: https://zenodo.org/records/7582475
- Contributors: Craig Risien (Oregon State University); Brandy Cervantes (Oregon State University); Melanie Fewings (Oregon State University) et al.
- Published: 2023-01-30 ; type: Dataset ; license: cc-by-4.0
- Size: 1010.5 MB in 1 file(s)
- Documentation: Long description of the programs, mooring history and combination method, keywords naming the variables, and two citing papers (Data in Brief; JGR Oceans).
- Shallow-profiler relevance: **related**. NH-10 mooring on the 81 m isobath off Newport, Oregon; regional context for the Oregon Offshore site (about 60 km away).

Hourly averaged, quality-controlled temperature, practical salinity and water-velocity records from the NH-10 mooring site (44.64 N, 124.30 W, 81 m, 18.5 km west of Newport), combining 1997 to 2021 data from six programs, plus daily seasonal cycles from a three-harmonic fit to each variable. One 1.06 GB zip.

- [LOW] The record description does not list file structure or variables; those are in the cited Data in Brief article.

## Air-sea fluxes and meteorology

### Direct Covariance Surface Stress and Heat Fluxes from the Ocean Observatories Initiative (OOI) Surface Moorings

- DOI: https://doi.org/10.5281/zenodo.18943993 ; Zenodo record: https://zenodo.org/records/18943993
- Contributors: James Edson (Woods Hole Oceanographic Institution)
- Published: 2026-03-10 ; type: Dataset ; license: cc-by-4.0
- Size: 28.6 MB in 4 file(s) ; documentation-like files: readmeFluxdata_v3.rtf, TestProgram.m, coare35vn.m
- Documentation: Full README (an RTF variable dictionary with definitions, units and a status-byte scheme), a runnable MATLAB test program that plots the direct-covariance fluxes against COARE 3.5 bulk fluxes, the COARE 3.5 code, and a clear description with contact and citation request.
- Shallow-profiler relevance: **related**. Direct-covariance flux measurements on four surface moorings, including one on the Endurance Array; useful for validating wind stress and heat flux.

Direct-covariance (eddy-correlation) surface stress and heat fluxes from FDCHP/DCFS systems on four OOI surface moorings (Global Irminger and Southern Ocean, Coastal Pioneer and Endurance). Ten-hertz data are recorded for 20 minutes each hour, motion-corrected (following Edson et al. 1998), and saved as MATLAB files with near-surface meteorological and oceanic data. The status byte Sbyte==0 marks the best data. Everything is MATLAB.

- [MEDIUM] Requires MATLAB experience; use Sbyte to select good data.

### 10 Years of Quality Controlled Surface Weather Measurements from the NSF Ocean Observatories Initiative (OOI) Coastal Endurance Array

- DOI: https://doi.org/10.5281/zenodo.18837431 ; Zenodo record: https://zenodo.org/records/18837431
- Contributors: Christopher Wingard (Oregon State University); Edward Dever (Oregon State University); Jonathan Fram (Oregon State University)
- Published: 2026-03-02 ; type: Dataset ; license: cc-by-4.0
- Size: 572.0 MB in 26 file(s) ; documentation-like files: ooi_metbk_example_matlab.mlx, ooi_metbk_example_python.ipynb
- Documentation: Description lists the reprocessing steps, the wind-gain correction and its justification, version scope, file organization by mooring and file type; plus Python (ipynb) and MATLAB (mlx) example scripts.
- Shallow-profiler relevance: **related**. Includes CE04OSSM, the Oregon Offshore surface mooring at the Endurance Oregon Offshore site (same site as the Oregon Offshore shallow profiler): an independent surface wind/SST/salinity record.

Ten-minute and hourly sea surface temperature, salinity and wind speed (and other ASIMET METBK variables) from the four OOI Coastal Endurance surface moorings (CE02SHSM, CE04OSSM, CE07SHSM, CE09OSSM), reprocessed from the Gold Copy THREDDS catalog: QC flags applied, precipitation rates calculated, conductivity despiked, wind corrected for magnetic declination, and all deployments concatenated. Per-deployment NetCDF files keep overlapping deployments; continuous files (NetCDF and Zarr) are averaged and monotonic in time.

- [MEDIUM] In version 1.1.0 only sea surface temperature, salinity and wind speed are fully QC'd.
- [MEDIUM] Wind speeds are adjusted upward by a gain factor of 1.1236 to correct a firmware underspeeding issue, based on comparison with direct-covariance wind measurements.

## Biogeochemistry and optics

### NSF-OOI Binned Fluorometric Chlorophyll-a, FDOM, and Backscatter, 2014-2026

- DOI: https://doi.org/10.5281/zenodo.22883844 ; Zenodo record: https://zenodo.org/records/22883844
- Contributors: Ian Black (Oregon State University)
- Published: 2026-09-21 ; type: Dataset ; license: cc-by-4.0
- Size: 1.4 GB in 53 file(s) ; documentation-like files: dataset_attributes.yaml
- Documentation: Description with numbered processing steps, file naming example, warnings, curator contact, plus dataset_attributes.yaml (CF variable definitions and units).
- Shallow-profiler relevance: **direct**. Includes RS01SBPS-FL (Slope Base), RS03AXPS-FL (Axial Base) and CE04OSPS-FL (Oregon Offshore) zips for the shallow profilers.

Median-binned fluorometric chlorophyll-a, fluorometric dissolved organic matter (FDOM) and optical backscatter from FL-series instruments, April 2014 to August 2026: 1-minute bins for fixed-depth instruments, per-profile 1-meter bins for profilers. Co-located quality-assessed pressure, temperature, salinity and density are included. QARTOD failures and human-in-the-loop fail annotations were removed before binning; each bin also carries a median absolute deviation and a count.

- [MEDIUM] Spikes, trends and signs of biofouling can remain; the authors point to the OOI BGC Best Practices guide for correcting them.
- [MEDIUM] For profilers the offset between the fluorometer and the CTD pressure sensor (up to about 20 cm) is not corrected, and some profiler datasets have gaps or accidental profile splits.
- [LOW] The curator notes not every dataset was inspected.

### NSF-OOI Spectral Absorption and Attenuation - Baseline Drift Corrected - Relative, 2014-2026

- DOI: https://doi.org/10.5281/zenodo.21812662 ; Zenodo record: https://zenodo.org/records/21812662
- Contributors: Ian Black (Oregon State University)
- Published: 2026-08-05 ; type: Dataset ; license: cc-by-4.0
- Size: no files listed in 0 file(s)
- Documentation: Description gives the drift-correction method, window sizes and rationale, an explicit statement of assumptions and limits, and an example; the file structure is defined in the parent record 21402583. The API lists no files.
- Shallow-profiler relevance: **related**. Variant of the binned spectral absorption/attenuation record, which includes RCA profiler data.

Absorption and attenuation data from the Binned Spectral Absorption and Attenuation record, adjusted for drift with a moving-window-minimum morphological baseline (pybaselines) at each wavelength: median filter (7 samples for time series, 5 for profiles), 8-day baseline window, baseline removed relative to the series minimum. Applies to a_pg, a_pg_baseline, a_pg_proportional and c_pg only. A *_minimum variable lets users shift the series back to a non-zero level.

- [HIGH] The method is experimental and valid for relative analyses; absolute values are less robust. It assumes slow signal changes are drift or biofouling, not real changes in the water.
- [MEDIUM] The API currently lists no files for this record.

### A 7-year Validated Nitrate Dataset from the NSF Ocean Observatories Initiative Global Irminger Sea Array

- DOI: https://doi.org/10.5281/zenodo.21629873 ; Zenodo record: https://zenodo.org/records/21629873
- Contributors: Andrew Reed (Woods Hole Oceanographic Institution)
- Published: 2026-07-27 ; type: Dataset ; license: cc-by-4.0
- Size: 38.9 MB in 2 file(s)
- Documentation: Description explains instruments, correction method, validation and what each file contains; no variable names/units or processing code given.
- Shallow-profiler relevance: **none**. Global Irminger Sea Array.

Validated nitrate from ISUS/SUNA sensors at the Global Irminger Sea Array, buoy (about 1 m) and near-surface instrument frame (12 m), summer 2018 to summer 2025. Each file holds measured nitrate, temperature-salinity corrected nitrate, drift-corrected nitrate and nitrate validated against bottle samples. Drift is corrected from post-cruise calibrations (following Plant et al. 2023).

- [MEDIUM] Even after correction the sensor can suffer lamp-fatigue drift, biofouling and spectral interference from bromide and CDOM.

### A 5-year Validated Nitrate Dataset from the Ocean Observatories Initiative Pioneer - New England Shelf Array

- DOI: https://doi.org/10.5281/zenodo.16986384 ; Zenodo record: https://zenodo.org/records/16986384
- Contributors: Andrew Reed (Woods Hole Oceanographic Institution)
- Published: 2026-07-27 ; type: Dataset ; license: cc-by-4.0
- Size: 43.8 MB in 3 file(s)
- Documentation: Description explains instruments, correction, validation and file contents; no variable names/units or processing code given.
- Shallow-profiler relevance: **none**. Coastal Pioneer New England Shelf Array.

Validated nitrate from ISUS/SUNA sensors at 7 m on the Pioneer inshore, central and offshore surface moorings (CP03ISSM, CP01CNSM, CP04OSSM), spring 2018 to fall 2022. Each file holds measured, temperature-salinity corrected, drift-corrected and bottle-validated nitrate. Drift correction follows Sakamoto (2009).

- [MEDIUM] Even after correction the sensor can suffer lamp-fatigue drift, biofouling and spectral interference from bromide and CDOM.

### NSF-OOI Binned Spectral Absorption and Attenuation, 2014-2026

- DOI: https://doi.org/10.5281/zenodo.21402584 ; Zenodo record: https://zenodo.org/records/21402584
- Contributors: Ian Black (Oregon State University); Christopher Wingard (Oregon State University)
- Published: 2026-07-17 ; type: Dataset ; license: cc-by-4.0
- Size: 44.8 GB in 41 file(s)
- Documentation: Long description: naming glossary for the zip folders, binning and interpolation rules, explicit exclusion criteria with thresholds, a warning, a file-structure table and a reference to the ac-s protocol document; plus an annotations JSON. (Only the first part of the description was read for this summary.)
- Shallow-profiler relevance: **direct**. Includes RCA-OR-SLOPE-PROFILER, RCA-AXIAL-PROFILER and CE-OR-OFFSHORE-PROFILER zips (profiling-platform ac-s at Slope Base, Axial Base and Oregon Offshore).

Median-binned (1 minute, or 1 m for profilers) spectral absorption (a_pg) and attenuation (c_pg) coefficients from Sea-Bird ac-s instruments at OOI sites, April 2014 to June 2026, linearly interpolated to 1 nm between 405 and 730 nm. Profiling datasets contain upward profiles only, binned to 1 m. Deployments were excluded for poor calibration, instrument failure, fewer than 10 days of data or fewer than 5 profiles; spectra were excluded for low reference counts, undefined values, positive slope or temperature outside the calibration range.

- [HIGH] Data are NOT corrected for instrument drift, and not all deployments have been thoroughly inspected.
- [MEDIUM] A drift-corrected, relative-only variant is record 21812662.

### 10 Years of Quality Controlled Carbonate Measurements from the NSF Ocean Observatories Initiative (OOI) Coastal Endurance Array

- DOI: https://doi.org/10.5281/zenodo.17883448 ; Zenodo record: https://zenodo.org/records/17883448
- Contributors: Christopher Wingard (Oregon State University); Edward Dever (Oregon State University); Jonathan Fram (Oregon State University)
- Published: 2025-12-16 ; type: Dataset ; license: cc-by-4.0
- Size: 87.2 MB in 12 file(s)
- Documentation: Description gives sensors, processing, merging with meteorological data, flux and carbonate calculations with references (Fassbender 2017; PyCO2SYS), a gap warning and file organization.
- Shallow-profiler relevance: **none**. Endurance Array surface moorings.

Hourly air and surface-water pCO2 from Pro-Oceanus CO2-Pro ATM sensors on the four Endurance surface moorings, merged with ASIMET sea surface temperature, salinity and wind speed, with automated and human-in-the-loop QC flags applied. The ocean-to-atmosphere pCO2 flux is recalculated, an estimated total alkalinity is added, and PyCO2SYS gives surface pH and aragonite saturation. Per-deployment NetCDF and continuous NetCDF/Zarr files for each mooring.

- [LOW] The record is gappy in time; a timestamp is omitted when neither air nor water pCO2 exists.
- [LOW] Per-deployment files have non-monotonic time because overlapping deployments are kept.

### Gap-Filled Dissolved Oxygen Data from the Ocean Observatories Initiative Endurance Array Inshore Moorings

- DOI: https://doi.org/10.5281/zenodo.15742508 ; Zenodo record: https://zenodo.org/records/15742508
- Contributors: Brandy Cervantes
- Published: 2025-06-26 ; type: Dataset ; license: cc-by-4.0
- Size: 671.4 MB in 2 file(s)
- Documentation: Description has an introduction, a step-by-step methods section (QARTOD, human-in-the-loop flags, profiler merge), and a per-file table of site, geographic range, time range and variables; cites Palevsky et al. 2023.
- Shallow-profiler relevance: **none**. Endurance Array inner-shelf moorings (CE01ISSM, CE06ISSM).

Near-surface dissolved oxygen at the Oregon (CE01ISSM) and Washington (CE06ISSM) inner-shelf moorings, 2014 to 2025, where periods of biofouling-corrupted optode data (Aanderaa 4831 at 7 m) are replaced by dissolved oxygen from the collocated profiler (averaged over 2-7 m), on a one-minute time base. Each file has the measured and corrected oxygen, practical salinity and temperature with QARTOD results and flags for the hybrid record.

- [HIGH] Optode oxygen suffers biofouling drift that raises daytime and lowers nighttime values; UV lamps from spring 2018 improved quality substantially.

### Bottle-calibrated dissolved oxygen profiles from yearly turn-around cruises for the Ocean Observations Initiative (OOI) Irminger Sea Array 2014-2022

- DOI: https://doi.org/10.26008/1912/bco-dmo.904721.1 ; Zenodo record: https://zenodo.org/records/14165389
- Contributors: Kristen Fogaren; Hilary Palevsky
- Published: 2023-07-19 ; type: Dataset ; license: cc-by-4.0
- Size: 233.9 KB in 1 file(s) ; documentation-like files: Bottle-calibrated dissolved oxygen (DO) profiles from yearly turn-around cruises for the Ocean Observations Initiative (OOI) Irminger Sea Array 2014 – 2022.pdf
- Documentation: An 18-page document with abstract, funding, cruise DOIs and dates, location, methods and sampling, SeaBird processing module table, oxygen calibration method, and per-cruise reports of events and problems.
- Shallow-profiler relevance: **none**. Global Irminger Sea Array.

Documentation for bottle-calibrated dissolved oxygen profiles from CTD casts on the nine yearly turn-around cruises (2014 to 2022) to the OOI Global Irminger Sea Array (60.46 N, 38.44 W): SBE 911plus CTD with SBE43 oxygen sensor processed with SeaBird software and calibrated against Winkler bottle oxygen, with Aanderaa optodes added on two cruises. Built for users who need field-calibrated oxygen that OOI does not provide in its standard data.

- [MEDIUM] The only file in this Zenodo record is the documentation PDF; the record's DOI is a BCO-DMO DOI, so the profile data themselves are presumably held at BCO-DMO (not verified here).

## Acoustics

### Ambient sound spectrograms between 2015-01-01 and 2021-01-01 for OOI low-frequency hydrophones

- DOI: https://doi.org/10.5281/zenodo.14048119 ; Zenodo record: https://zenodo.org/records/14048119
- Contributors: John Ragland; Shima Abadi
- Published: 2024-11-06 ; type: Dataset ; license: cc-by-4.0
- Size: 1.4 GB in 1 file(s)
- Documentation: One-sentence description of the spectral method and averaging parameters, plus keywords; no description of the files, variables, units or layout.
- Shallow-profiler relevance: **related**. Low-frequency hydrophones, including RCA hydrophones; not the shallow profilers.

Ambient-sound spectrograms for the OOI low-frequency hydrophones, 2015-01-01 to 2021-01-01: power spectral density estimates by the Welch method with median averaging, 15-minute averaging time and 512 points per segment. A single 1.5 GB zip.

- [MEDIUM] The file layout, variables and units are not documented in the record.

### Ambient sound cross-correlations between OOI hydrophones: Central Caldera / Eastern Caldera, 2015-2022

- DOI: https://doi.org/10.5281/zenodo.10680364 ; Zenodo record: https://zenodo.org/records/10680364
- Contributors: John Ragland (University of Washington); Shima Abadi (University of Washington)
- Published: 2024-02-19 ; type: Dataset ; license: cc-by-4.0
- Size: 6.3 GB in 1 file(s)
- Documentation: A one-line overview in the description; no description of variables, units, processing or file structure.
- Shallow-profiler relevance: **related**. Hydrophones at Axial Seamount (Eastern and Central Caldera) on the Regional Cabled Array.

One-hour-resolution ambient-sound cross-correlations between the OOI hydrophones at the Eastern and Central Caldera (Axial Seamount), 2015 to 2022, in a single 6.7 GB NetCDF file. Continues Ragland et al. (doi 10.1121/10.0009232).

- [MEDIUM] Processing and variables must be taken from the cited paper; the record does not describe them.

## Imagery and fauna annotations

### Fauna Annotations for ROPOS Dive R2226 from Southern Hydrate Ridge (VISIONS'22, 2022)

- DOI: https://doi.org/10.5281/zenodo.23814460 ; Zenodo record: https://zenodo.org/records/23814460
- Contributors: Nikola Jensen (Smith College); Katharine Bigham (University of Washington)
- Published: 2026-10-30 ; type: Dataset ; license: cc-by-4.0
- Size: no files listed in 0 file(s)
- Documentation: Detailed description: survey geometry, camera, processing, 16 morphotype classes with taxa, CSV column definitions, reliability caveat, linked manuscript and trained model. The API currently lists no files.
- Shallow-profiler relevance: **related**. Regional Cabled Array site (Southern Hydrate Ridge), but camera/ROV imagery, not the shallow profilers.

577 images (every tenth along transects) from ROPOS dive R2226 at Southern Hydrate Ridge (22 Aug 2022, about 105 x 140 m around Einstein's Grotto) with 6,640 bounding-box annotations of megafauna. Annotations were generated with a YOLOv8 model and verified by hand in Roboflow. Annotation CSV columns: filename, width, height, class, xmin, ymin, xmax, ymax (pixels from the top-left corner). A companion 2011 survey is record 23812677; the trained model is on Hugging Face.

- [MEDIUM] The Zenodo API lists no files for this record (the description names an images folder and an annotations CSV); check that the files are available before relying on it.
- [LOW] Brittle star and squat lobster classes are included but the authors consider them unreliable.

### Fauna Annotations for ROPOS Dive R1463 from Southern Hydrate Ridge (VISIONS'11, 2011)

- DOI: https://doi.org/10.5281/zenodo.23812677 ; Zenodo record: https://zenodo.org/records/23812677
- Contributors: Nikola Jensen (Smith College); Katharine Bigham (University of Washington)
- Published: 2026-10-30 ; type: Dataset ; license: cc-by-4.0
- Size: no files listed in 0 file(s)
- Documentation: Detailed description: survey, camera, color correction, 18 morphotype classes with taxa, CSV column definitions, reliability caveat, linked manuscript and model. The API currently lists no files.
- Shallow-profiler relevance: **related**. Regional Cabled Array site (Southern Hydrate Ridge), but ROV imagery, not the shallow profilers.

984 images and 14,100 bounding-box annotations of megafauna from ROPOS dive R1463 at Southern Hydrate Ridge (17-19 Aug 2011), color corrected and cropped to match the 2022 survey (record 23814460). Same YOLOv8-plus-manual-verification annotation method and the same CSV columns.

- [MEDIUM] The Zenodo API lists no files for this record; check availability before relying on it.
- [LOW] Brittle star and squat lobster classes are considered unreliable by the authors.

### CAMDSB103 August 2022 to August 2023 Fauna Annotations

- DOI: https://doi.org/10.5281/zenodo.22134596 ; Zenodo record: https://zenodo.org/records/22134596
- Contributors: Katharine Bigham (University of Washington); Ada Carter (University of Washington)
- Published: 2026-08-28 ; type: Dataset ; license: cc-by-4.0
- Size: 8.0 GB in 1 file(s)
- Documentation: Description gives image count and dates, 12 annotation classes, image processing, directory/annotation/YAML layout (YOLOv11), the raw-image location, and a describing paper for class definitions; no separate README.
- Shallow-profiler relevance: **related**. RCA digital still camera at Southern Hydrate Ridge, not the shallow profilers.

A fully annotated subset of imagery from the RCA digital still camera CAMDSB103 at Southern Hydrate Ridge: 50,820 images from 10 Aug 2022 to 27 Aug 2023, annotated with 12 fauna classes (for example Anoplopoma, Asteroidea, Chionoecetes, Eptatretus, Sebastes, Zoarcidae). Images were downsized to 1024 x 1024 with bicubic interpolation. Layout follows YOLOv11 (images/, labels/, data.yaml). Delivered as a single 8.5 GB tar. Class definitions are in Bigham and Carter (Limnology and Oceanography: Methods, doi 10.1002/lom3.70057); raw images are on the OOI raw data server.

## Software and guides

### Ocean-Data-Lab/ooipy: v1.3.0 — restore LF data access after irisws-timeseries retirement

- DOI: https://doi.org/10.5281/zenodo.22287273 ; Zenodo record: https://zenodo.org/records/22287273
- Contributors: John Ragland (Woods Hole Oceanographic Institution); Felix Schwock (University of Washington); Don Setiawan (University of Washington) et al.
- Published: 2026-09-03 ; type: Software ; license: mit-license
- Size: 1.8 MB in 1 file(s)
- Documentation: Short README (purpose, badges, link to Read the Docs) plus detailed release notes in the description; full documentation is external (ooipy.readthedocs.io).
- Shallow-profiler relevance: **related**. Tools for RCA low-frequency hydrophone data (not the shallow profilers).

OOIPY v1.3.0, a Python toolbox for acquiring and analyzing OOI data that are not available through the M2M API, notably broadband hydrophone data from the OOI Raw Data Server, with spectrogram and power-spectral-density tools. This release migrates low-frequency hydrophone requests to EarthScope fdsnws-dataselect after the irisws-timeseries service was retired on 2026-08-26, applying the old server-side processing client-side with obspy. MIT license.

- [MEDIUM] In this release correct=True now warns, because compute_spectrogram and compute_psd_welch apply the calibration a second time.
- [LOW] The Zenodo record is a release snapshot; the live documentation is on Read the Docs.

### bitbucket.org/ooicgsn/cgsn-parsers

- DOI: https://doi.org/10.5281/zenodo.21223785 ; Zenodo record: https://zenodo.org/records/21223785
- Contributors: Christopher Wingard (Oregon State University); Paul Whelan (Woods Hole Oceanographic Institution); Samuel Dahlberg (Woods Hole Oceanographic Institution) et al.
- Published: 2026-07-06 ; type: Software ; license: mit-license
- Size: 4.7 MB in 1 file(s)
- Documentation: README (purpose, directory organization, requirements, contributing) and description; limited per-parser documentation; example notebooks are in the repository.
- Shallow-profiler relevance: **none**. Parsers for the uncabled Coastal and Global mooring control systems.

cgsn-parsers v0.17.0: Python modules and shell scripts that parse raw log files from the custom OOI surface and profiler mooring control systems (binary, ASCII, ASCIIHEX or mixed) into JSON. Values are not converted to scientific units (counts stay counts); only an epoch timestamp is computed. Used by the OSU and WHOI operations teams. The source is on Bitbucket and mirrored to GitHub for Zenodo. MIT license, provided as-is.

### github.com/oceanobservatories/ooi-data-explorations

- DOI: https://doi.org/10.5281/zenodo.18880912 ; Zenodo record: https://zenodo.org/records/18880912
- Contributors: Christopher Wingard (Oregon State University); Craig Risien (Oregon State University); Russell Desiderio (Oregon State University) et al.
- Published: 2026-03-05 ; type: Software ; license: mit-license
- Size: 30.9 MB in 1 file(s)
- Documentation: Top-level README plus sub-READMEs for the Python, MATLAB and R folders, an instrument-class nomenclature table, example scripts and notebooks, and contribution instructions.
- Shallow-profiler relevance: **related**. General-purpose access code for any OOI instrument via the M2M API, including the cabled arrays.

ooi-data-explorations v0.3.1: MATLAB, Python and R modules and example scripts to request, download and clean OOI data through the M2M API, written for the user community and used by the OOI data teams for QC reviews. Includes a Python package (with a pyOOI module and bottle-sample tools), a MATLAB toolbox and R examples. MIT license, provided as-is.

### bitbucket.org/ooicgsn/cgsn-processing

- DOI: https://doi.org/10.5281/zenodo.17065555 ; Zenodo record: https://zenodo.org/records/17065555
- Contributors: Christopher Wingard (Oregon State University); Paul Whelan (Woods Hole Oceanographic Institution); Samuel Dahlberg (Woods Hole Oceanographic Institution) et al.
- Published: 2025-09-05 ; type: Software ; license: mit-license
- Size: 3.2 MB in 1 file(s)
- Documentation: README (purpose, directory organization, requirements) and description; example notebooks are in the repository; limited per-processor documentation.
- Shallow-profiler relevance: **none**. Processing for the uncabled Coastal and Global moorings.

cgsn-processing v0.2.1: Python modules and shell scripts that turn the JSON files produced by cgsn-parsers into NetCDF (calibration coefficients applied, derived variables calculated, metadata added) for loading into an ERDDAP server, as used by the OSU and WHOI operations teams. Python 3.12. MIT license, provided as-is.

### A model for community-driven development of best practices: the Ocean Observatories Initiative Biogeochemical Sensor Data Best Practices and User Guide

- DOI: https://doi.org/10.3389/fmars.2024.1358591 ; Zenodo record: https://zenodo.org/records/14165765
- Contributors: Hilary Palevsky; Sophie Clayton; Heather Benway et al.
- Published: 2024-04-03 ; type: Publication ; license: cc-by-4.0
- Size: 2.0 MB in 1 file(s) ; documentation-like files: fmars-11-1358591.pdf
- Documentation: A peer-reviewed article (Frontiers in Marine Science, 2024) describing the process in full.
- Shallow-profiler relevance: **related**. About the community process that produced the BGC Best Practices guide, which covers the sensors on the shallow profilers.

Describes how the NSF-funded OOI Biogeochemical Sensor Data Working Group developed the GOOS-endorsed OOI Biogeochemical Sensor Data Best Practices and User Guide: a diverse team, an inclusive process, an iterative review with beta testers, and a user-friendly structure with flowcharts and worked examples with pseudo-code. Offered as a roadmap for other community best-practice efforts. The record's DOI is the article DOI (10.3389/fmars.2024.1358591).

- [LOW] This is a process paper, not a data or how-to document; the how-to is in record 14165277.

### OOI Biogeochemical Sensor Data Best Practices and User Guide

- DOI: https://doi.org/10.25607/OBP-1865.2 ; Zenodo record: https://zenodo.org/records/14165277
- Contributors: Hilary Palevsky; Sophie Clayton; Dariia Atamanchuk (Dalhousie University) et al.
- Published: 2023-07-12 ; type: Publication ; license: cc-by-4.0
- Size: 7.4 MB in 1 file(s) ; documentation-like files: OOI Biogeochemical Sensor Data Best Practices and User Guide - Version 1.1.1 - with July-dated GOOS Endorsement Certificate on p2 - Updated DOI.pdf
- Documentation: A 135-page, GOOS-endorsed guide (version 1.1.1, July 2023) with a Quick Start chapter and chapters on oxygen, nitrate, carbonate system chemistry and bio-optics, flowcharts and worked examples with pseudo-code.
- Shallow-profiler relevance: **direct**. Covers the sensors on the shallow profilers: oxygen optodes and SBE 43, SUNA/ISUS nitrate, SAMI-pH, SAMI-CO2, and the fluorometer/backscatter family.

The OOI Biogeochemical Sensor Data Best Practices and User Guide: how to turn OOI biogeochemical sensor data into science-ready products, including calibration and validation against discrete samples. Written by the OOI Biogeochemical Sensor Data Working Group; Palevsky and Clayton lead. Citation: Palevsky, Clayton, et al. (2023), DOI 10.25607/OBP-1865.2. Endorsed by the GOOS Biogeochemistry Panel, July 2023.

---

*Regenerate with `python tools/gen_datasets.py` in the prototype-userguide repo; curation lives in `tools/zenodo_curation.json`.*
