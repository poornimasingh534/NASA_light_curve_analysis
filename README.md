# 📈 TESS Light Curve Analysis with Lomb–Scargle Periodogram

##  Introduction
This initiative conducts a time-series examination of light curve data from TESS (Transiting Exoplanet Survey Satellite) to identify periodic fluctuations in an astronomical object. The procedure entails data cleansing, normalization, detrending, periodicity detection through the Lomb–Scargle periodogram, and visualization via phase-folded light curves.

---

## 🛰 Data Source
- Mission: NASA TESS  
- File Format: FITS (.fits)    
- Flux Utilized: PDCSAP_FLUX 
###  Why PDCSAP_FLUX?
The PDCSAP flux is processed by the TESS pipeline to remove instrumental systematics and long-term trends, making it suitable for variability and period analysis.

---
### Columns used
- TIME – Time of observation (days)
- PDCSAP_FLUX – Corrected stellar flux
- QUALITY – Data quality flags

Only data points with QUALITY == 0 and valid numerical values were used to ensure reliable scientific analysis.

---

## 🧪 Research Goals
- Clean and preprocess the TESS light curve data
- Eliminate instrumental/systematic trends
- Identify periodic signals
- Confirm identified periods using phase-folded light curves

---

## 🛠 Tools & Libraries
- Python 3  
- numpy  
- matplotlib  
- astropy  
- scipy  

---

## ⚙️ Methodology

### Data Cleaning
- Excluded data points with non-zero quality indicators
- Removed NaN and infinite values

### Normalization
- Flux adjusted using the median value

### Detrending
- used Savitzky–Golay filter to eliminate long-term trends

### Period Detection
- Applied Lomb–Scargle periodogram
- Extracted the dominant period from the highest power

### Phase Folding
- Folded the light curve based on the identified period

---

## OutcomesThe TESS light curve showed a distinct periodic signal.
A prominent dominant peak may be seen in the Lomb-Scargle periodogram.
A smooth and consistent pattern may be seen in the phase-folded light curve.

Detected Period: The time frame (in days) that corresponds to the strongest Lomb-Scargle peak

---
## scientific interpretation
The phase-folded light curve and observed periodicity point to inherent star variability. Among the potential astrophysical reasons are:
Rotation of stars with surface characteristics like star spots
Variability in pulsation
Binary system modulation (based on the geometry of the light curve)

Instead of transit-like events, rotational or pulsational variability is favored by the phase-folded curve's smoothness

---
## Limitations
- Analysis limited to single-sector TESS data
- No formal uncertainty or false-alarm probability estimation
- No cross-matching with known variable star catalogs

These limitations are typical for an introductory astronomy research project.

---

## Learning Outcomes
- Managing astronomical FITS data
- Techniques for time-series analysis
- Detection of periods using Lomb–Scargle
- Data processing in a research context

---

## Internship Relevance
This project demonstrates skills relevant to astronomy and astrophysics internships, including:
- Handling real NASA observational data
- Astronomical time-series preprocessing
- Period detection using professional methods
- Scientific interpretation of light curve
