# ENV.md: the machine every MEASURED number comes from

Recorded 2026-12-06 (UTC) on Chameleon CHI@TACC node "vim-node" (instance fgim-merging).

Summary
- CPU: 2 x Intel Xeon Gold 6240R @ 2.40 GHz (Cascade Lake), 24 cores per socket, 2 threads per core, 96 hardware threads.
- NUMA: 2 nodes. Node 0 = CPUs 0,2,...,94 (socket 0), node 1 = CPUs 1,3,...,95 (socket 1). CPU c and c+48 are
  hyperthread siblings of one physical core.
- Memory 187 GiB, no swap. Disk: 419 GB root (398 GB free at start).
- OS Ubuntu 24.04.5 LTS, gcc 13.3.0, cmake 3.28.3, Python 3.12.3, faiss-cpu 1.16.1, numpy 2.5.5.
- No GPU.

Fixed thread setting (all build and merge runs, every method)
- 24 threads = the 24 physical cores of one NUMA node, one hardware thread per core, memory bound to that node:
  lane 0: numactl --physcpubind=0,2,4,...,46 --membind=0
  lane 1: numactl --physcpubind=1,3,5,...,47 --membind=1
- Search: 1 thread (inside the same pinned process), warm cache, median of 3 timed passes.
- Two lanes may run at the same time (one job per lane). Data preparation runs pinned to node 1
  (numactl --cpunodebind=1 --membind=1, 48 threads) while lane 0 runs timed jobs.

Raw output

```
## lscpu
Architecture:                            x86_64
CPU op-mode(s):                          32-bit, 64-bit
Address sizes:                           46 bits physical, 48 bits virtual
Byte Order:                              Little Endian
CPU(s):                                  96
On-line CPU(s) list:                     0-95
Vendor ID:                               GenuineIntel
Model name:                              Intel(R) Xeon(R) Gold 6240R CPU @ 2.40GHz
CPU family:                              6
Model:                                   85
Thread(s) per core:                      2
Core(s) per socket:                      24
Socket(s):                               2
Stepping:                                7
CPU(s) scaling MHz:                      62%
CPU max MHz:                             4000.0000
CPU min MHz:                             1000.0000
BogoMIPS:                                4800.00
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush dts acpi mmx fxsr sse sse2 ss ht tm pbe syscall nx pdpe1gb rdtscp lm constant_tsc art arch_perfmon pebs bts rep_good nopl xtopology nonstop_tsc cpuid aperfmperf pni pclmulqdq dtes64 monitor ds_cpl vmx smx est tm2 ssse3 sdbg fma cx16 xtpr pdcm pcid dca sse4_1 sse4_2 x2apic movbe popcnt tsc_deadline_timer aes xsave avx f16c rdrand lahf_lm abm 3dnowprefetch cpuid_fault epb cat_l3 cdp_l3 intel_ppin ssbd mba ibrs ibpb stibp ibrs_enhanced tpr_shadow flexpriority ept vpid ept_ad fsgsbase tsc_adjust bmi1 avx2 smep bmi2 erms invpcid cqm mpx rdt_a avx512f avx512dq rdseed adx smap clflushopt clwb intel_pt avx512cd avx512bw avx512vl xsaveopt xsavec xgetbv1 xsaves cqm_llc cqm_occup_llc cqm_mbm_total cqm_mbm_local dtherm ida arat pln pts hwp hwp_act_window hwp_epp hwp_pkg_req vnmi pku ospke avx512_vnni md_clear flush_l1d arch_capabilities ibpb_exit_to_user
Virtualization:                          VT-x
L1d cache:                               1.5 MiB (48 instances)
L1i cache:                               1.5 MiB (48 instances)
L2 cache:                                48 MiB (48 instances)
L3 cache:                                71.5 MiB (2 instances)
NUMA node(s):                            2
NUMA node0 CPU(s):                       0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94
NUMA node1 CPU(s):                       1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35,37,39,41,43,45,47,49,51,53,55,57,59,61,63,65,67,69,71,73,75,77,79,81,83,85,87,89,91,93,95
Vulnerability Gather data sampling:      Mitigation; Microcode
Vulnerability Indirect target selection: Mitigation; Aligned branch/return thunks
Vulnerability Itlb multihit:             KVM: Mitigation: VMX disabled
Vulnerability L1tf:                      Not affected
Vulnerability Mds:                       Not affected
Vulnerability Meltdown:                  Not affected
Vulnerability Mmio stale data:           Mitigation; Clear CPU buffers; SMT vulnerable
Vulnerability Reg file data sampling:    Not affected
Vulnerability Retbleed:                  Mitigation; Enhanced IBRS
Vulnerability Spec rstack overflow:      Not affected
Vulnerability Spec store bypass:         Mitigation; Speculative Store Bypass disabled via prctl
Vulnerability Spectre v1:                Mitigation; usercopy/swapgs barriers and __user pointer sanitization
Vulnerability Spectre v2:                Mitigation; Enhanced / Automatic IBRS; IBPB conditional; PBRSB-eIBRS SW sequence; BHI SW loop, KVM SW loop
Vulnerability Srbds:                     Not affected
Vulnerability Tsa:                       Not affected
Vulnerability Tsx async abort:           Mitigation; TSX disabled
Vulnerability Vmscape:                   Mitigation; IBPB before exit to userspace

## core map (cpu,node,core) first 52
CPU NODE SOCKET CORE
  0    0      0    0
  1    1      1    1
  2    0      0    2
  3    1      1    3
  4    0      0    4
  5    1      1    5
  6    0      0    6
  7    1      1    7
  8    0      0    8
  9    1      1    9
 10    0      0   10
 11    1      1   11
 12    0      0   12
 13    1      1   13
 14    0      0   14
 15    1      1   15
 16    0      0   16
 17    1      1   17
 18    0      0   18
 19    1      1   19
 20    0      0   20
 21    1      1   21
 22    0      0   22
 23    1      1   23
 24    0      0   24
 25    1      1   25
 26    0      0   26
 27    1      1   27
 28    0      0   28
 29    1      1   29
 30    0      0   30
 31    1      1   31
 32    0      0   32
 33    1      1   33
 34    0      0   34
 35    1      1   35
 36    0      0   36
 37    1      1   37
 38    0      0   38
 39    1      1   39
 40    0      0   40
 41    1      1   41
 42    0      0   42
 43    1      1   43
 44    0      0   44
 45    1      1   45
 46    0      0   46
 47    1      1   47
 48    0      0    0
 49    1      1    1
 50    0      0    2

## numactl --hardware
available: 2 nodes (0-1)
node 0 cpus: 0 2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78 80 82 84 86 88 90 92 94
node 0 size: 95136 MB
node 0 free: 85332 MB
node 1 cpus: 1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71 73 75 77 79 81 83 85 87 89 91 93 95
node 1 size: 96745 MB
node 1 free: 88131 MB
node distances:
node   0   1 
  0:  10  21 
  1:  21  10 

## free -h
               total        used        free      shared  buff/cache   available
Mem:           187Gi       3.9Gi       169Gi       5.6Mi        15Gi       183Gi
Swap:             0B          0B          0B

## df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda3       419G   18G  384G   5% /

## OS
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
VERSION="24.04.5 LTS (Noble Numbat)"
6.8.0-151-generic

## toolchain
gcc (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0
cmake version 3.28.3
Python 3.12.3
faiss-cpu       1.16.1
h5py            3.16.0
matplotlib      3.11.2
numpy           2.5.5
pandas          3.1.2
PyYAML          6.0.4
scikit-learn    1.9.1
scipy           1.18.1

## GPU
bash: line 1: nvidia-smi: command not found
```
