cmake_minimum_required(VERSION 3.16)
project(abi_mismatch LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(core STATIC core/core.cpp)
target_include_directories(core PUBLIC core)
target_compile_definitions(core PUBLIC CORE_LEGACY_ABI=1)

add_library(adapter STATIC adapter/adapter.cpp)
target_include_directories(adapter PUBLIC adapter)
target_link_libraries(adapter PUBLIC core)

add_executable(service app/main.cpp)
target_link_libraries(service PRIVATE adapter)

add_executable(abi_probe tests/abi_probe.cpp)
target_link_libraries(abi_probe PRIVATE core)
