#    Sample rate: 48000 Hz     #These are just predictions for V4 no HP
#    Samples:     9600
#    Bit depth:   24
#    Channels:    mono

import soundfile as sf
import math
from pathlib import Path

data_ir_name_from_baus = Path('/home/tengu/ir-inspector/data')

for wav in sorted(data_ir_name_from_baus.glob('*.wav')):
    print(wav.name)
    file_size = wav.stat().st_size

    read_file = sf.read(wav)

    samples, sample_rate = read_file

    bit_depth = math.floor((file_size / len(samples)) * 8)

    print(f'Sample Rate: {sample_rate}Hz')
    print(f'Samples: {len(samples)}')
    print(f'Bit depth: {bit_depth}')
