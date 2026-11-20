cmake_minimum_required(VERSION 3.22)
project(vector_index_merging_drivers CXX)

# FGIM is compiled from a *patched copy* of third_party/pg-fast-merging that
# scripts/build_all.sh prepares under build/patched/. The submodule itself is
# never modified. HNSW-Merger is header-only and is used unmodified.
set(FGIM_SOURCE_DIR "" CACHE PATH "Patched copy of pg-fast-merging")
set(HNSWMERGER_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../third_party/HNSWMerger/HNSW-Merger"
    CACHE PATH "HNSW-Merger header directory")
option(VIM_NATIVE "Compile with -march=native (recommended on the benchmark host)" ON)

if (NOT FGIM_SOURCE_DIR OR NOT EXISTS "${FGIM_SOURCE_DIR}/src/fgim.cpp")
    message(FATAL_ERROR "Set -DFGIM_SOURCE_DIR=<patched pg-fast-merging copy>. Use scripts/build_all.sh.")
endif ()
if (NOT EXISTS "${HNSWMERGER_DIR}/extension.h")
    message(FATAL_ERROR "HNSW-Merger headers not found in ${HNSWMERGER_DIR}. Run: git submodule update --init")
endif ()

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
find_package(OpenMP REQUIRED)

set(ARCH_FLAGS "")
if (VIM_NATIVE)
    set(ARCH_FLAGS -march=native)
endif ()

# ---------------------------------------------------------------- FGIM lib
# Flags mirror upstream pg-fast-merging/CMakeLists.txt.
file(GLOB FGIM_SOURCES "${FGIM_SOURCE_DIR}/src/*.cpp")
add_library(fgim_patched STATIC ${FGIM_SOURCES})
target_include_directories(fgim_patched PUBLIC "${FGIM_SOURCE_DIR}/src/include" "${FGIM_SOURCE_DIR}/src")
target_compile_definitions(fgim_patched PUBLIC NDEBUG HAVE_CXX0X)
target_compile_options(fgim_patched PUBLIC -fpic -ftree-vectorize -Ofast ${ARCH_FLAGS})
target_link_libraries(fgim_patched PUBLIC OpenMP::OpenMP_CXX)

add_executable(vim_fgim fgim_driver.cpp)
target_include_directories(vim_fgim PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}")
target_link_libraries(vim_fgim PRIVATE fgim_patched)

# ------------------------------------------------------------ HNSW-Merger
# Upstream Makefile: g++ -O3 -fopenmp (+ warning suppressions). We add the
# same -march flag as FGIM so both methods use the same SIMD level.
add_executable(vim_hnswmerger hnswmerger_driver.cpp)
target_include_directories(vim_hnswmerger PRIVATE "${CMAKE_CURRENT_SOURCE_DIR}" "${HNSWMERGER_DIR}")
target_compile_options(vim_hnswmerger PRIVATE -O3 ${ARCH_FLAGS}
                       -Wno-write-strings -Wno-unused-result -Wno-format)
target_link_libraries(vim_hnswmerger PRIVATE OpenMP::OpenMP_CXX)

install(TARGETS vim_fgim vim_hnswmerger RUNTIME DESTINATION bin)
