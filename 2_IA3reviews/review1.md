# Reviewer 1	 

## Summary
The paper presents a "two-phase dataflow" algorithm for SpMV on Cerebras.

## Strengths
the paper introduces a more precise performance model on the cerebras system than previous SOTA
the fundamental problem is of high research and industrial relevance

## Weaknesses
Novelty. I might be missing it, but I don't see any new algorithmic technique that we are learning from implementing SpMV on the Cerebras system.
The presentation could be improved to enable someone reading the manuscript to reproduce the work.
I am not sure the experimental evaluation is fair nor that it supports the claims of the paper.

## Comments for Authors
The presentation of the paper can be greatly improved. In its current state is really hard to understand the value of the contribution of the work presented here.

The background section does not really provide the background to understand the topic of the paper: how to design an efficient spmv algorithm for the cerebras system. The related work section is pretty much not existent. What I would like to read there is which ideas and techniques can be used or not into the context of this work. The following section that constitute the method part of do not enable the reader to understand and reproduce the approach. To be honest, I am not sure why the algorithm is labeled as "dataflow". I was left with the impression that the algorithm presented is not much different from other SpMV approaches and this might be symptom that important details are missing.

Concerning the experimental setup, there are few things that I am not sure make fair comparisons especially with a GPU system. First, in the space you can fit a WSE-3 you could fix 16 GPUs, if I am not mistaken. Second, the paper here is comparing the compute capability of an entire wafer against a fraction of it and this would be roughly speaking without accounting for the process differences. If the authors want to make a comparison between the two, I think they should find some metric by which the two system can be compared and make the rationale explicit in the paper.

Another aspect that didn't sound right in the experimental evaluation is that author fixed the cusparse algorithm rather arbitrarily. The several algorithm shipped with the linear algebra libraries offer best performance each in different cases. I would have preferred a comparison with the best per matrix.

Finally, it emerges from the experimental evaluation that the prototype built by the authors might be limited in the size of the matrix it can process. It is not clear where that limitation is coming from, but it is conveniently aligned with the size of the local memory in the PE of the cerebras chip. This is morally equivalent to limiting the size of the matrix to what can fit in LDS/shared memory.


