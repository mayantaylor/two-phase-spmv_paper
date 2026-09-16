## CE computational performance and memory bandwidth

Building off of the [benchmarking paper](https://dl.acm.org/doi/pdf/10.1145/3731599.3767438) for the WSE-2.


### Theoretical peak performance:
Can be estimated as in the paper: 
$$\text{SIMD lanes} \times \text{\#PEs} \times 1.1\ \mathrm{GHz} \times \text{FMA}$$
Where the WSE-3 supports 
- updated 128-bit SIMD (4 32-bit lanes)
- ~900,000 PEs
- assume FMA is still at 1 op per cycle (this is what the WSE-2 achieves, but at 850 MHz)?

Similarly, they compute estimated peak bandwidth " by multiplying
the total amount of read and write memory by the computational
performance. This is because each PE’s instruction latency in the
WSE-2 is longer than the memory read or write access latency."

### SRAM banks:
The WSE-2 has 8 SRAM banks, which is seen in a performance dropoff for TRIAD with strides evenly divisible by 8. Run a similar TRIAD benchmark to estimate the number of SRAM banks on the WSE-3. It's likely that there are still 8 banks, as SRAM capacity hasn't changed much from generation 2 to 3.

### FP Throughput vs Latency:
**Kernel 1** — Dependent chain:

One accumulator, N back-to-back FMAs where each one must consume the previous result (this is similar to the SpMV pattern):

```text
acc = 0
repeat N times:
    acc = fmac(acc, a, b)     // acc depends on acc from previous iteration
```

This forces the pipeline to stall on every issue until the prior result is forwarded, so elapsed_cycles / N converges to the true latency of one FMA through the pipeline.

**Kernel 2** — Independent chains:

 k separate accumulators, each updated in round-robin so no instruction depends on the one immediately before it:

```text
acc[0..k-1] = 0
repeat N times:
    for j in 0..k-1:
        acc[j] = fmac(acc[j], a, b) 
```

Total instructions issued = k\*N. As you increase k, elapsed_cycles / (k\*N) should fall from latency (when k=1, this degenerates to Kernel 1) toward throughput (ideally 1 cycle/op if the FMA unit is fully pipelined).

*Thoughts wrt spmv in particular: right now, the implementation uses something closer to Kernel 1. Perhaps a reordering would be helpful to maximize pipelining of flops.*
