cmake_minimum_required(VERSION 3.20)
project(track1_wasm3_bench LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

set(WASM3_ROOT "/home/kami/blackbox-sentinel/third_party/wasm3")
set(WASM3_LIB "${WASM3_ROOT}/build/source/libm3.a")

add_executable(bench_wasm3 bench_wasm3.cpp)
target_include_directories(bench_wasm3 SYSTEM PRIVATE "${WASM3_ROOT}/source")
target_link_libraries(bench_wasm3 PRIVATE "${WASM3_LIB}" m)
target_compile_options(bench_wasm3 PRIVATE -O3 -Wall -Wextra -Wpedantic -Werror)

enable_testing()
add_test(
    NAME TestWasm3Slice1
    COMMAND bench_wasm3
        "${CMAKE_CURRENT_SOURCE_DIR}/../build/modbus_mbap_guard.wasm"
        "${CMAKE_CURRENT_SOURCE_DIR}/../build/iec104_guard.wasm"
        100000
)