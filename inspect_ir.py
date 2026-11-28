#    Sample rate: 48000 kHz     #These are just predictions for V4 no HP
#    Samples:     9600
#    Bit depth:   24
#    Channels:    mono

import soundfile as sf

read_file = sf.read('/home/tengu/ir-inspector/data/MES 4X12 V30 V4 no HP.wav')

print(read_file)