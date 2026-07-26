import wave
import math
import struct
import array

# Generate crisp 3-knock wooden door audio sample (44100Hz, 16-bit Mono)
sample_rate = 44100
duration_sec = 1.2
num_samples = int(sample_rate * duration_sec)
samples = array.array('h', [0] * num_samples)

# 3 knock pulse start times (in seconds)
knock_times = [0.1, 0.24, 0.40]

for knock_start in knock_times:
    start_idx = int(knock_start * sample_rate)
    knock_len = int(sample_rate * 0.12) # 120ms knock duration
    
    for i in range(knock_len):
        idx = start_idx + i
        if idx >= num_samples:
            break
        
        t = i / sample_rate
        # Transient click (high freq) + Body resonance (low freq ~160Hz)
        transient = math.sin(2 * math.pi * 2200 * t) * math.exp(-t * 120)
        body = math.sin(2 * math.pi * 160 * t) * math.exp(-t * 35)
        sub = math.sin(2 * math.pi * 85 * t) * math.exp(-t * 25)
        
        val = (transient * 0.4 + body * 0.8 + sub * 0.5)
        val = max(-1.0, min(1.0, val))
        
        # 16-bit integer scale
        sample_int = int(val * 28000)
        samples[idx] = max(-32767, min(32767, samples[idx] + sample_int))

# Write WAV file first
wav_path = r'c:\Users\carri\ana-sitem\public\sounds\knock.wav'
with wave.open(wav_path, 'w') as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(sample_rate)
    wf.writeframes(samples.tobytes())

print("Generated crisp knock WAV successfully!")
