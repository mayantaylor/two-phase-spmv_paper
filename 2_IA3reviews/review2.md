# Reviewer 2

## Summary
This work presents a sparse matrix-vector algorithm for the Cerebras Wafer-Scale Engine. It demonstrates an improvement over a GPU implementation and shows how dataflow architectures could be well-suited for sparse workloads in the future.

## Strengths
Showcases a novel use case of WSE
Algorithm is very well-described

## Weaknesses
The pre-processing step is not included in the performance.
Though they note that the GPU comparison is limited and they intend to do more in future work, I think including more comparable baseline (i.e., a GPU that could use shared memory) would be better to evaluate against.

## Comments for Authors
The use of WSE for SpMV is an interesting direction to consider, especially considering SpMV's importance across a variety of domains. Though the initial results are promising and the weaknesses are noted by the author, I would like to have seen more comparisons with GPUs, as well as an indication of how much preprocessing impacts performance. Without those, the work is promising but its potential impact is not clear.
