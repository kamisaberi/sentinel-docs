cmake_minimum_required(VERSION 3.20)
project(paper_c_bench_10k LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_executable(bench_prod_so_10k bench_prod_so_10k.cpp)
target_include_directories(bench_prod_so_10k PRIVATE "/home/kami/blackbox-sentinel/include")
target_compile_options(bench_prod_so_10k PRIVATE -O3 -march=native -Wall -Wextra -Wpedantic)
target_link_libraries(bench_prod_so_10k PRIVATE dl)

enable_testing()
add_test(NAME TestProdSo10kSmoke COMMAND bench_prod_so_10k
    "$ENV{HOME}/.sentinel/fuzz_corpora/paper_c/differential_suite.pcap"
    "/usr/local/lib/blackbox/ics_guard_dissector_plugin.so" 1 1)