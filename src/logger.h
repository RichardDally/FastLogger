#pragma once

#include <spdlog/spdlog.h>
#include <string>
#include <memory>

class Logger {
public:
    Logger(const std::string& name, const std::string& filename, bool truncate, int level, bool console);
    
    void set_level(int level);
    void set_pattern(const std::string& pattern);
    void log(int level, const std::string& msg);
    void flush();

    // Exposed for C++ unit tests to verify internal state
    std::string get_name() const;

private:
    std::shared_ptr<spdlog::logger> logger_;
};
