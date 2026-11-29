#    Sample rate: 48000 Hz     #These are just predictions for V4 no HP
#    Samples:     9600
#    Bit depth:   24
#    Channels:    mono

import soundfile as sf
import math
from pathlib import Path

ir_path = Path('/home/tengu/ir-inspector/data/MES 4X12 V30 V5.wav')

file_size = ir_path.stat().st_size

read_file = sf.read(ir_path)

#print(read_file)

samples, sample_rate = read_file

bit_depth = math.floor((file_size / len(samples)) * 8)

print(f'Sample Rate: {sample_rate}Hz')
print(f'Samples: {len(samples)}')
print(f'Bit depth: {bit_depth}')
