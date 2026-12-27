cmake_minimum_required(VERSION 3.20)
project(bench_native_tier_a LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(WASM3_ROOT "/home/kami/blackbox-sentinel/third_party/wasm3")
set(WASM3_LIB "${WASM3_ROOT}/build/source/libm3.a")

add_executable(bench_native bench_native.cpp)
target_include_directories(bench_native SYSTEM PRIVATE "${WASM3_ROOT}/source")
target_link_libraries(bench_native PRIVATE "${WASM3_LIB}" m dl)
target_compile_options(bench_native PRIVATE -O3 -Wall -Wextra -Wpedantic -Werror)

enable_testing()
add_test(
    NAME TestNativeAndTamperProbe
    COMMAND bench_native
        "${CMAKE_CURRENT_SOURCE_DIR}/../build"
        "${CMAKE_CURRENT_SOURCE_DIR}/../../../academic_thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers/industrial_dossier/stage2_native_tier_a.json"
        100000
)