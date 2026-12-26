# CMake generated Testfile for 
# Source directory: /home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3
# Build directory: /home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/build
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test([=[TestWasm3Slice1]=] "/home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/build/bench_wasm3" "/home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/../build/modbus_mbap_guard.wasm" "/home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/../build/iec104_guard.wasm" "100000")
set_tests_properties([=[TestWasm3Slice1]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/CMakeLists.txt;16;add_test;/home/kami/sentinel-docs/temp/future/track1_bytecode_spkg/bench_wasm3/CMakeLists.txt;0;")
