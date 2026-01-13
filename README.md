# 📈 TESS Light Curve Analysis with Lomb–Scargle Periodogram

##  Introduction
This initiative conducts a time-series examination of light curve data from TESS (Transiting Exoplanet Survey Satellite) to identify periodic fluctuations in an astronomical object. The procedure entails data cleansing, normalization, detrending, periodicity detection through the Lomb–Scargle periodogram, and visualization via phase-folded light curves.

---

## 🛰 Data Source
- Mission: NASA TESS  
- File Format: FITS (.fits)  
- Data Type: Light Curve  
- Flux Utilized: PDCSAP_FLUX  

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
- Employed Savitzky–Golay filter to eliminate long-term trends

### Period Detection
- Applied Lomb–Scargle periodogram
- Extracted the dominant period from the highest power

### Phase Folding
- Folded the light curve based on the identified period

---

## 📊Results
- A distinct periodic signal was identified
- Period verified through the phase-folded light curve

---

## Learning Outcomes
- Managing astronomical FITS data
- Techniques for time-series analysis
- Detection of periods using Lomb–Scargle
- Data processing in a research context

---

## Internship Relevance
This project showcases essential skills needed for internships in observational astronomy and undergraduate research initiatives.
