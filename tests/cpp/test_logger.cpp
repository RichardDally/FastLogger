#include <catch2/catch_test_macros.hpp>
#include "../../src/logger.h"
#include <fstream>
#include <cstdio>

TEST_CASE("Logger creation and basic properties", "[logger]") {
    Logger logger("test_cpp", "", false, 20); // INFO level
    REQUIRE(logger.get_name() == "test_cpp");
}

TEST_CASE("Logger file output and formatting", "[logger]") {
    std::string test_file = "test_cpp_output.log";
    std::remove(test_file.c_str());

    {
        Logger logger("file_logger", test_file, true, 20);
        logger.set_pattern("%n - %v");
        logger.log(20, "Hello C++ test");
        logger.log(10, "Should not appear"); // debug
        logger.flush();
    } // Logger goes out of scope and flushes/closes

    std::ifstream infile(test_file);
    REQUIRE(infile.good());
    
    std::string line;
    std::getline(infile, line);
    REQUIRE(line == "file_logger - Hello C++ test");
    
    // Check there is no second line
    std::getline(infile, line);
    REQUIRE(infile.eof());

    infile.close();
    std::remove(test_file.c_str());
}
