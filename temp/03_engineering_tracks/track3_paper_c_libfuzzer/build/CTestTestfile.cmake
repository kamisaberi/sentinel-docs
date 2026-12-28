# CMake generated Testfile for 
# Source directory: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer
# Build directory: /home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test([=[TestReplayIcsSanitized]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build/replay_fuzz_ics_guard" "/home/kami/.sentinel/fuzz_corpora/paper_c/ics")
set_tests_properties([=[TestReplayIcsSanitized]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;69;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;0;")
add_test([=[TestReplayCcsdsSanitized]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build/replay_fuzz_ccsds_guard" "/home/kami/.sentinel/fuzz_corpora/paper_c/ccsds")
set_tests_properties([=[TestReplayCcsdsSanitized]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;70;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;0;")
add_test([=[TestReplayNetSanitized]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build/replay_fuzz_net_guard" "/home/kami/.sentinel/fuzz_corpora/paper_c/net")
set_tests_properties([=[TestReplayNetSanitized]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;71;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;0;")
add_test([=[TestReplayMotionSanitized]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build/replay_fuzz_motion_guard" "/home/kami/.sentinel/fuzz_corpora/paper_c/motion")
set_tests_properties([=[TestReplayMotionSanitized]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;72;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;0;")
add_test([=[TestReplayVisionSanitized]=] "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/build/replay_fuzz_vision_guard" "/home/kami/.sentinel/fuzz_corpora/paper_c/vision")
set_tests_properties([=[TestReplayVisionSanitized]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;73;add_test;/home/kami/sentinel-docs/temp/03_engineering_tracks/track3_paper_c_libfuzzer/CMakeLists.txt;0;")
