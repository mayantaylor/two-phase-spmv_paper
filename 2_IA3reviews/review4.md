# Reviewer 4

## Summary
This paper proposes an implementation of SpMV for Cerebras systems based on 1D collectives. The proposed design covers two sparse formats—CSR and COO—and three ways of mapping the coefficients of matrix A to the PEs—blocked, cyclic, and random. To characterize the communication, the authors refined the performance model for 1D collectives proposed by Luczynski et al. The experimental evaluation is performed on a set of matrices with various sizes and sparsities. The authors evaluate the performance of SpMV on a CS-3 system and compare it with the performance achieved on an NVIDIA H200 GPU.

## Strengths
The topic of the paper is highly relevant to the IA^3 workshop.

The paper targets the implementation of an irregular algorithm (SpMV) on a novel AI accelerator.

The implementation considers different matrix formats and different strategies for mapping the sparse matrix onto the PEs.

## Weaknesses
While the authors use Tungsten, a non-public programming model, they do not provide sufficient details about it. As a result, some aspects of the implementation and evaluation are unclear. The authors also do not motivate the use of Tungsten over the general-purpose, publicly available CSL language.

The experimental evaluation could be improved (see “Comments for Authors” below).

The authors claim that this is the first SpMV implementation for Cerebras systems. However, the Cerebras SDK includes a publicly available implementation of SpMV for hypersparse matrices in CSL. The authors should have compared both the design and performance of their implementation with those of Cerebras’s publicly available implementation.

In my opinion, the performance model is not well integrated into the rest of the paper.

## Comments for Authors
The paper addresses an important topic, and the general scheme to implement SpMV is sound.

In general, I believe that there is value in this paper, but it requires more work to be ready for publication. In particular, I would recommend addressing the following issues.

It would have helped to have more details on the implementation. For example:
- It would have helped to have an illustration of the overall implementation scheme including examples illustrating the three mappings considered.
- It is unclear how the data transfers between host and device are performed in Tungsten. For example, are there primitives similar to the CSL host-device data transfers allowing to transfer and at the same time distribute the data across the grid? If so, depending on the mapping adopted, is it necessary to add some padding to have the same number of elements sent to each PE?
- What does the preprocessing entail? From Section VII.B, it looks like the binaries contain also the data to be transferred to the device (and not solely the code). Is this correct? Are the matrices embedded in the binary?
- It would have been useful to have an explanation of the motivation for using a proprietary programming model rather than CSL, which would have made some aspects of the implementation less obscure.
- For clarity, the authors should have indicated that the implementation addresses only matrices that fit the device.
The experimental evaluation has the following issues:
- It is not clear if the host-device data transfers are included in the runtime (for GPU, I believe that CPU-GPU data transfers are included).
- Even if not included in the runtime, the authors should have included the pre-processing costs, and at least a breakdown of the preprocessing time required to constructs the matrix layout to be loaded to the device and to build the binary.
- There is not a good comparison of all the proposed implementation choices. For example, Fig. 3 compares CSR and COO, but it does not indicate the mapping used. Fig. 6 considers the 3 mappings, but only two indicate the ones that fit the device and the one that don't. Fig. 7 includes only the coo/cyclic implementation. Performance results covering all the data representation/data mapping combinations are missing.
- It is not clear that the communication model is an important addition to the paper. For example, Section VII.C indicates that it is not a good prediction tool. In Figure 7, it is not clear the value of adding a model time to a real, measured compute time. Probably reducing the communication model discussion and add more details on the implementation could strengthen the paper.
In general, it would have been better to have a more organized ablation study.
