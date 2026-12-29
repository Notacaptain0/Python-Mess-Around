import numpy as np
import scipy
import sounddevice as sd
import soundfile as sf

def play():

 # Load wave file

 data, sample_rate = sf.read("sample1.wav ")

    # display sample rate and array shape

 print(f"Sample rate: {sample_rate} Hz")
 print(f"Data shape: {data.shape}")
 
 #play audio

 sd.play(data, samplerate=sample_rate)
 sd.wait()


 # call the function to run it
play()
