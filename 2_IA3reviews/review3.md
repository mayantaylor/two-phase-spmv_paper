# Reviewer 3

## Summary
This paper proposes a two phase dataflow algorithm for SpMV on the Cerebras Wafer-Scale Engine (WSE). The WSE is a hardware accelerator with almost 1 million processing elements (PE), and promises low-latency, high-bandwidth memory access. The motivation of utilizing WSE is to retrieve better memory throughput, since SpMV is memory bound. The paper discusses a two phase approach, where the data is distributed according to a locality assumption. After that two simple 1D collective phases happen: a broadcast and a reduced row.

The approach is implemented using the Tungsten and Paint framework, which is not yet public. The results largely show improved scalability and comparison against the cuSparse also has positive results.

## Strengths
This paper is written well. I like the idea of implementing SpMV on this accelerator. However, I did not find any reference for the Tungsten and paint framework. Is there any publication related to that? The author should cite this. Also, I think comparing this approach to PIM implementation should be more fair.

## Weaknesses
See the Strengths.

## Comments for Authors
This paper is written well. I like the idea of implementing SpMV on this accelerator. However, I did not find any reference for the Tungsten and paint framework. Is there any publication related to that? The author should cite this. Also, I think comparing this approach to PIM implementation should be more fair.
