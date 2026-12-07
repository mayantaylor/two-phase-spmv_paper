# Shared sample setup for the data-layout figures (gen_coo_to_pe.py, gen_systolic_stream.py).
# Edit here and rerun both generators so the figures stay consistent.
#
# Matrix:  A[i,j] -> PE(i % P_r, j % P_c), stored in column-major COO order.
# Vector:  x[k]   -> PE(k % P_r, k % P_c), stored in index order.

N = 11                 # matrix is N x N, x has N entries
Pr, Pc = 2, 3          # PE grid (coprime, so x spreads over every PE)
PE = (1, 1)            # PE to highlight
# PE column 1 holds x1, x4, x7, x10; draining top-down they arrive as
# x4, x10 (from PE (0,1)), then x1, x7 (from PE (1,1)).
# PE (1,1) has nonzeros only in columns 1 and 10, so it skips x4, hits x10
# and x1, and skips x7 (x4 and x7 are needed by PE (0,1)).
# Column-major storage puts column 1 before column 10, so j_sys = 2,2,2,1,1.
nnz = [(0, 0), (5, 0),
       (1, 1), (3, 1), (4, 1), (7, 1),
       (3, 2),
       (2, 3), (9, 3),
       (0, 4), (6, 4),
       (5, 5), (10, 5),
       (6, 6),
       (8, 7),
       (1, 8),
       (3, 9), (10, 9),
       (5, 10), (9, 10)]

nnz.sort(key=lambda t: (t[1], t[0]))                 # column-major


def pe_of(i, j):
    return (i % Pr, j % Pc)


def x_home(k):
    return (k % Pr, k % Pc)


# Nonzeros (COO indices) and x entries stored on the highlighted PE
mine = [n for n, (i, j) in enumerate(nnz) if pe_of(i, j) == PE]
xmine = [k for k in range(N) if x_home(k) == PE]


def systolic_order(pc):
    """x indices in the order they arrive at every PE of PE column pc:
    PEs drain top-down, each sending its own x values in stored (index) order."""
    return [k for r in range(Pr) for k in range(N) if x_home(k) == (r, pc)]
