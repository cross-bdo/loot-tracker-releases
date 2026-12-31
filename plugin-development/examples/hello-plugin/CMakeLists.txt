cmake_minimum_required(VERSION 3.21)
project(HelloPlugin LANGUAGES CXX)

find_package(Qt6 6.6 REQUIRED COMPONENTS Core Qml)
set(CMAKE_AUTOMOC ON)
set(LOOT_TRACKER_SDK "${CMAKE_CURRENT_SOURCE_DIR}/../../plugin-sdk/include" CACHE PATH
    "Loot Tracker plugin SDK include directory")

add_library(hello-plugin MODULE hello.cpp)
set_target_properties(hello-plugin PROPERTIES PREFIX "")
target_compile_features(hello-plugin PRIVATE cxx_std_17)
target_include_directories(hello-plugin PRIVATE "${LOOT_TRACKER_SDK}")
target_link_libraries(hello-plugin PRIVATE Qt6::Core Qt6::Qml)
qt_add_resources(hello-plugin hello_page
    PREFIX "/plugins/hello-plugin"
    FILES Hello.qml)
