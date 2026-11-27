cmake_minimum_required(VERSION 3.16)
project(turret_core LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(turret_core SHARED
    cpp/math_ops.cpp
)
