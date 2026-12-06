## the Cerebras performance model
$C_{broadcast} = N / P + L * P$

$C_{reduce} = N/P + L_{weave} * P$

$C_{compute} = N_{nnz}$

The L parameters agree with what we've found ($L=2, L_{weave}=9$)
- they model based on 1 FMAC per cycle --> agrees with benchmarks
- we didn't explicitly model this, but we definitely don't get this efficiency

**Takeaway:** the models are basically identical, except for compute.
Our compute is not nearly as efficient...
- Is this our bug? Need to do assembly analysis
- Is it an artifact of their precomputation?
- Even with Claude working on mine, can't get to 1 cycle per nonzero. I don't really think they're getting this the model is just underestimating. Need to validate once I have Sandia AI.

## FP arithmetic parameters
Throughput:
- 1 mul or mul-add per cycle (SIMD-1)
- 2 adds or subtracts per cycle (SIMD-2)

Latency:
- single cycle latency regardless of whether data is coming from SRAM, registers, or fabric (down ramp)

Float16 supports much higher SIMD rates.

**Fabric:**
Can send and receive float32 on each cycle in each of four directions.

**Clock rate (for CS-3):**

Without power throttling: 750 MHz

With power throttling: 1.2 GHz 

Note: thermal throttling is implemented via insertion of NOPs
