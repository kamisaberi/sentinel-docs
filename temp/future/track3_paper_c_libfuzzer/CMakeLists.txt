cmake_minimum_required(VERSION 3.20)
project(paper_c_libfuzzer LANGUAGES C CXX)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

find_package(Threads REQUIRED)
find_package(OpenSSL REQUIRED)
find_package(SentinelCenturyPillars QUIET PATHS /usr/local/lib/cmake/SentinelCenturyPillars)

set(SENTINEL_SDK_INC "/home/kami/blackbox-sentinel/include")
set(CORPUS_ROOT "$ENV{HOME}/.sentinel/fuzz_corpora/paper_c")

set(FUZZ_COMPILE_FLAGS   -O1 -g -fno-omit-frame-pointer -Wall -Wextra -fsanitize=fuzzer,address,undefined)
set(FUZZ_LINK_FLAGS      -fsanitize=fuzzer,address,undefined)
set(REPLAY_COMPILE_FLAGS -O1 -g -fno-omit-frame-pointer -fsanitize=address,undefined)
set(REPLAY_LINK_FLAGS    -fsanitize=address,undefined)

function(add_guard_fuzzer TARGET_NAME GUARD_DIR GUARD_MACRO PLUGIN_CPP EXTRA_LIBS)
    file(GLOB_RECURSE GUARD_SRCS "${GUARD_DIR}/src/*.cpp" "${GUARD_DIR}/src/*.c")
    add_executable(${TARGET_NAME}
        "${CMAKE_CURRENT_SOURCE_DIR}/fuzz_driver.cpp"
        "${PLUGIN_CPP}"
        ${GUARD_SRCS}
    )
    target_include_directories(${TARGET_NAME} PRIVATE
        "${GUARD_DIR}/include"
        "${SENTINEL_SDK_INC}"
    )
    target_compile_definitions(${TARGET_NAME} PRIVATE ${GUARD_MACRO}=1)
    if(TARGET SentinelCenturyPillars::sentinel_century_pillars)
        target_compile_definitions(${TARGET_NAME} PRIVATE SENTINEL_HAS_CENTURY_PILLARS=1)
        target_link_libraries(${TARGET_NAME} PRIVATE SentinelCenturyPillars::sentinel_century_pillars)
    endif()
    target_compile_options(${TARGET_NAME} PRIVATE ${FUZZ_COMPILE_FLAGS})
    target_link_options(${TARGET_NAME} PRIVATE ${FUZZ_LINK_FLAGS})
    target_link_libraries(${TARGET_NAME} PRIVATE Threads::Threads m ${EXTRA_LIBS})

    set(REPLAY_NAME "replay_${TARGET_NAME}")
    add_executable(${REPLAY_NAME}
        "${CMAKE_CURRENT_SOURCE_DIR}/replay_main.cpp"
        "${PLUGIN_CPP}"
        ${GUARD_SRCS}
    )
    target_include_directories(${REPLAY_NAME} PRIVATE
        "${GUARD_DIR}/include"
        "${SENTINEL_SDK_INC}"
    )
    target_compile_definitions(${REPLAY_NAME} PRIVATE ${GUARD_MACRO}=1)
    if(TARGET SentinelCenturyPillars::sentinel_century_pillars)
        target_compile_definitions(${REPLAY_NAME} PRIVATE SENTINEL_HAS_CENTURY_PILLARS=1)
        target_link_libraries(${REPLAY_NAME} PRIVATE SentinelCenturyPillars::sentinel_century_pillars)
    endif()
    target_compile_options(${REPLAY_NAME} PRIVATE ${REPLAY_COMPILE_FLAGS})
    target_link_options(${REPLAY_NAME} PRIVATE ${REPLAY_LINK_FLAGS})
    target_link_libraries(${REPLAY_NAME} PRIVATE Threads::Threads m ${EXTRA_LIBS})
endfunction()

add_guard_fuzzer(fuzz_ics_guard    "/home/kami/ics-guard"    "FUZZ_TARGET_ICS"    "/home/kami/ics-guard/tools/sentinel_plugin/ics_guard_plugin.cpp"       "OpenSSL::Crypto")
add_guard_fuzzer(fuzz_ccsds_guard  "/home/kami/ccsds-guard"  "FUZZ_TARGET_CCSDS"  "/home/kami/ccsds-guard/tools/sentinel_plugin/ccsds_guard_plugin.cpp"   "")
add_guard_fuzzer(fuzz_net_guard    "/home/kami/net-guard"    "FUZZ_TARGET_NET"    "/home/kami/net-guard/tools/sentinel_plugin/net_guard_plugin.cpp"       "OpenSSL::Crypto")
add_guard_fuzzer(fuzz_motion_guard "/home/kami/motion-guard" "FUZZ_TARGET_MOTION" "/home/kami/motion-guard/tools/sentinel_plugin/motion_guard_plugin.cpp" "")
add_guard_fuzzer(fuzz_vision_guard "/home/kami/vision-guard" "FUZZ_TARGET_VISION" "/home/kami/vision-guard/tools/sentinel_plugin/vision_guard_plugin.cpp" "")

enable_testing()
add_test(NAME TestReplayIcsSanitized    COMMAND replay_fuzz_ics_guard    "${CORPUS_ROOT}/ics")
add_test(NAME TestReplayCcsdsSanitized  COMMAND replay_fuzz_ccsds_guard  "${CORPUS_ROOT}/ccsds")
add_test(NAME TestReplayNetSanitized    COMMAND replay_fuzz_net_guard    "${CORPUS_ROOT}/net")
add_test(NAME TestReplayMotionSanitized COMMAND replay_fuzz_motion_guard "${CORPUS_ROOT}/motion")
add_test(NAME TestReplayVisionSanitized COMMAND replay_fuzz_vision_guard "${CORPUS_ROOT}/vision")