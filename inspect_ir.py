#    Sample rate: 48000 Hz     #These are just predictions for V4 no HP
#    Samples:     9600
#    Bit depth:   24
#    Channels:    mono

import soundfile as sf
import math


read_file = sf.read('/home/tengu/ir-inspector/data/MES 4X12 V30 V4 no HP.wav')

#print(read_file)

samples, sample_rate = read_file

bit_depth = math.floor((28880 / len(samples)) * 8)

print(f'Sample Rate: {sample_rate}Hz')
print(f'Samples: {len(samples)}')
print(f'Bit depth: {bit_depth}')
