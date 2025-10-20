
return y




def compute_spectrogram(y, sr, n_fft=4096, hop_length=512):
# STFT magnitude (linear)
S = np.abs(librosa.stft(y, n_fft=n_fft, hop_length=hop_length))
S_db = librosa.amplitude_to_db(S, ref=np.max)
return S_db




def detect_peaks(S_db, neighborhood_size=(20, 10), amp_min=-40):
# Use a maximum filter to find local peaks
# neighborhood_size = (freq_bins, time_bins)
max_filtered = maximum_filter(S_db, size=neighborhood_size)
peaks_mask = (S_db == max_filtered)
# apply amplitude threshold to ignore low-energy peaks
peaks_mask &= (S_db > amp_min)
peaks = np.argwhere(peaks_mask)
# peaks are (freq_bin, time_bin)
return peaks




def generate_fingerprint(filepath, pre_emphasis=True, fan_value=DEFAULT_FAN_VALUE, amp_min=-40):
y, sr = librosa.load(filepath, sr=None, mono=True)
y = pre_process_audio(y, sr, pre_emphasis=pre_emphasis)
S_db = compute_spectrogram(y, sr)
peaks = detect_peaks(S_db, neighborhood_size=PEAK_NEIGHBORHOOD_SIZE, amp_min=amp_min)
# Sort peaks by time
peaks = peaks[peaks[:, 1].argsort()]
# Convert peaks to hashes
hashes = peaks_to_hashes(peaks, fan_value)
return hashes




def peaks_to_hashes(peaks, fan_value=DEFAULT_FAN_VALUE):
# Create (freq1, freq2, delta_t) hashes
hashes = []
for i in range(len(peaks)):
for j in range(1, fan_value):
if i + j < len(peaks):
freq1 = int(peaks[i][0])
freq2 = int(peaks[i + j][0])
t1 = int(peaks[i][1])
t2 = int(peaks[i + j][1])
delta_t = t2 - t1
if MIN_HASH_TIME_DELTA <= delta_t <= MAX_HASH_TIME_DELTA:
# Pack into a small immutable tuple
hashes.append((freq1, freq2, delta_t, t1))
return hashes
