
FP performance on CS-3 and CS-4 for float32 (from Ilya Sharapov at Cerebras):
### FP arithmetic:
Throughput:
- 1 mul or mul-add per cycle (SIMD-1)
- 2 adds or subtracts per cycle (SIMD-2)

Latency:
- single cycle latency regardless of whether data is coming from SRAM, registers, or fabric (down ramp)

Float16 supports much higher SIMD rates.

### Fabric:
Can send and receive float32 on each cycle in each of four directions.

### Clock rate (for CS-3):
Without power throttling: 750 MHz

With power throttling: 1.2 GHz 

Note: thermal throttling is implemented via insertion of NOPs
