# CMake generated Testfile for 
# Source directory: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/bench_10k
# Build directory: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/bench_10k/build
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test([=[TestProdSo10kSmoke]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/bench_10k/build/bench_prod_so_10k" "/home/kami/.sentinel/fuzz_corpora/paper_c/differential_suite.pcap" "/usr/local/lib/blackbox/ics_guard_dissector_plugin.so" "1" "1")
set_tests_properties([=[TestProdSo10kSmoke]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/bench_10k/CMakeLists.txt;14;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/bench_10k/CMakeLists.txt;0;")
