from astropy.io import fits
import numpy as np
import matplotlib.pyplot as plt
from astropy.timeseries import LombScargle
from scipy.signal import savgol_filter
hdu1=fits.open("tess2019198215352-s0014-0000000159717514-0150-s_lc.fits")
hdu1.info()
data= hdu1[1].data
print (data.columns)
time = data['TIME']
flux = data['PDCSAP_FLUX']
quality= data['QUALITY']
mask = (quality==0) & np.isfinite(time) & np.isfinite(flux)
clean_time = time[mask]
clean_flux = flux [mask]
norm_flux = clean_flux/np.median(clean_flux)
window = 101 if len(norm_flux)>101 else 31
trend = savgol_filter(norm_flux,window,2)
detrended_flux= norm_flux-trend+1
print("basic statistics")
print("mean flux",np.mean(detrended_flux))
print("std flux:",np.std(detrended_flux))
plt.figure(figsize=(8,5))
plt.scatter(clean_time,detrended_flux,s = 5)
plt.xlabel("time(bjd)")
plt.ylabel("flux(brightness)")
plt.title("tess light curve")
plt.show()
ls = LombScargle(clean_time, detrended_flux)

frequency, power = ls.autopower(
    minimum_frequency=1/2,   # ignore long trends
    maximum_frequency=10,
    samples_per_peak=5
)
# Remove very-low-frequency dominance
valid = frequency > 1.0
frequency = frequency[valid]
power = power[valid]
period = 1/frequency[np.argmax(power)]
print("detected periods (days):",period)
plt.figure(figsize=(8,4))
plt.plot(1/frequency,power)
plt.xlim(0.2,2)
plt.xlabel("power(days)")
plt.ylabel("power")
plt.title("lombscargle periodgram")
plt.show()
phase = (clean_time%period)/period
plt.figure(figsize=(8,4))
plt.scatter(phase,detrended_flux,s=4)
plt.xlabel("phase")
plt.ylabel("normalised flux")
plt.title("phase folded light curve")
plt.show()
hdu1.close()
