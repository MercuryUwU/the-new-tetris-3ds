# The New Tetris (USA), recompiled from scratch, for the Nintendo 3DS (rt64-3ds).
cmake_minimum_required(VERSION 3.20)
project(NewTetris3DS LANGUAGES C CXX ASM)

set(G_ROOT "${CMAKE_CURRENT_LIST_DIR}/../..")
set(G_GEN "${G_ROOT}/build")
set(RT64_3DS_DIR "${G_ROOT}/lib/rt64-3ds" CACHE PATH "rt64-3ds checkout")
set(RT64_3DS_NMR_DIR "${G_ROOT}/lib/N64ModernRuntime")
add_subdirectory("${RT64_3DS_DIR}" "${CMAKE_CURRENT_BINARY_DIR}/rt64-3ds")

file(GLOB FUNC_SOURCES CONFIGURE_DEPENDS "${G_GEN}/RecompiledFuncs/*.c")
add_library(RecompiledFuncs STATIC ${FUNC_SOURCES})
target_include_directories(RecompiledFuncs PRIVATE
    "${G_GEN}/RecompiledFuncs" "${CMAKE_CURRENT_LIST_DIR}" "${G_ROOT}/include"
    "${RT64_3DS_NMR_DIR}/N64Recomp/include" "${RT64_3DS_NMR_DIR}/ultramodern/include" "${RT64_3DS_NMR_DIR}/librecomp/include")
target_compile_options(RecompiledFuncs PRIVATE
    -O2 -fno-strict-aliasing -w -Wno-implicit-function-declaration -Wno-error=implicit-function-declaration
    # The runtime ends game threads with an exception; recompiled frames need unwind tables.
    -fexceptions -funwind-tables
    "SHELL:-include ${CMAKE_CURRENT_LIST_DIR}/tnt_host_protos.h"
    # preempt_checks.sh's checks at each function's start.
    "SHELL:-include ${RT64_3DS_DIR}/include/rt64_3ds_preempt.h")

add_executable(NewTetris3DS
    main_3ds.cpp
    recomp_api_3ds.cpp
    overlays_3ds.cpp
    "${G_GEN}/rsp/tnt_audio.cpp")
target_include_directories(NewTetris3DS PRIVATE
    "${CMAKE_CURRENT_LIST_DIR}" "${G_ROOT}/include" "${G_GEN}/RecompiledFuncs"
    "${RT64_3DS_NMR_DIR}/N64Recomp/include" "${RT64_3DS_NMR_DIR}/thirdparty")
target_compile_options(NewTetris3DS PRIVATE -O2 -Wno-unused-parameter)
set_source_files_properties("${G_GEN}/rsp/tnt_audio.cpp" PROPERTIES COMPILE_OPTIONS "-O3;-fno-strict-aliasing")
target_link_libraries(NewTetris3DS PRIVATE
    recomp_3ds rt64_3ds RecompiledFuncs ultramodern librecomp citro3d ctru m)
target_link_options(NewTetris3DS PRIVATE "-Wl,-Map,${CMAKE_CURRENT_BINARY_DIR}/NewTetris3DS.map")

set(G_VERSION "v1.0")
set(G_TITLE "The New Tetris")
set(G_DESCRIPTION "The New Tetris for 3DS ${G_VERSION} - native port")
add_3dsx(NewTetris3DS TITLE "${G_TITLE}" DESCRIPTION "${G_DESCRIPTION}"
         ICON "${CMAKE_CURRENT_LIST_DIR}/icon.png")
include("${RT64_3DS_DIR}/cmake/Cia.cmake")
add_cia(NewTetris3DS RSF "${RT64_3DS_DIR}/cia/template.rsf" TITLE "${G_TITLE}" PRODUCT "NTETRIS-3DS" UNIQUEID 0xF8C7E
        ICON "${CMAKE_CURRENT_LIST_DIR}/icon.png" DESCRIPTION "${G_DESCRIPTION}" AUTHOR "${G_VERSION}"
        BANNER_CGFX "${CMAKE_CURRENT_LIST_DIR}/banner.cgfx" BANNER_WAV "${CMAKE_CURRENT_LIST_DIR}/banner.wav"
        OLD3DS_MODE 80MB)
