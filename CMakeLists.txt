cmake_minimum_required(VERSION 3.15...3.27)
project(fastlog LANGUAGES CXX)

# Find pybind11 (automatically provided by scikit-build-core during pip install)
find_package(pybind11 CONFIG REQUIRED)

# Automatically download and build spdlog so the user doesn't have to install it
include(FetchContent)
FetchContent_Declare(
    spdlog
    GIT_REPOSITORY https://github.com/gabime/spdlog.git
    GIT_TAG        v1.12.0 # Use a stable release
)
# Make sure spdlog builds as a static library to avoid missing .so/.dll files at runtime
set(SPDLOG_BUILD_SHARED_LIBS OFF CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(spdlog)

# Create a static library for the C++ Logger core (used by both pybind11 and tests)
add_library(fastlog_lib STATIC src/logger.cpp)
target_link_libraries(fastlog_lib PRIVATE spdlog::spdlog)
set_target_properties(fastlog_lib PROPERTIES POSITION_INDEPENDENT_CODE ON)

# Create the Python extension module
pybind11_add_module(fastlog_core src/fastlog_core.cpp)

# Link our core library and spdlog to the extension
target_link_libraries(fastlog_core PRIVATE fastlog_lib spdlog::spdlog)

# Tell CMake where to put the compiled binary (.so / .pyd)
install(TARGETS fastlog_core DESTINATION fastlog)

# C++ Unit Tests (Catch2)
option(FASTLOG_BUILD_TESTS "Build C++ tests" OFF)
if(FASTLOG_BUILD_TESTS)
    FetchContent_Declare(
      Catch2
      GIT_REPOSITORY https://github.com/catchorg/Catch2.git
      GIT_TAG        v3.4.0
    )
    FetchContent_MakeAvailable(Catch2)

    add_executable(cpp_tests tests/cpp/test_logger.cpp)
    target_link_libraries(cpp_tests PRIVATE fastlog_lib Catch2::Catch2WithMain spdlog::spdlog)
    
    # Enable CTest integration
    enable_testing()
    include(CTest)
    include(Catch)
    catch_discover_tests(cpp_tests)
endif()
