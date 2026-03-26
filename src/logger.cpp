#include "logger.h"
#include <spdlog/sinks/basic_file_sink.h>
#include <spdlog/sinks/stdout_color_sinks.h>

#include <vector>

Logger::Logger(const std::string& name, const std::string& filename, bool truncate, int level, bool console) {
    std::vector<spdlog::sink_ptr> sinks;
    
    if (console || filename.empty()) {
        sinks.push_back(std::make_shared<spdlog::sinks::stderr_color_sink_mt>());
    }
    
    if (!filename.empty()) {
        auto file_sink = std::make_shared<spdlog::sinks::basic_file_sink_mt>(filename, truncate);
        sinks.push_back(file_sink);
    }

    logger_ = std::make_shared<spdlog::logger>(name, sinks.begin(), sinks.end());
    set_level(level);
}

void Logger::set_level(int level) {
    spdlog::level::level_enum spd_level = spdlog::level::info;
    if (level >= 50) spd_level = spdlog::level::critical;
    else if (level >= 40) spd_level = spdlog::level::err;
    else if (level >= 30) spd_level = spdlog::level::warn;
    else if (level >= 20) spd_level = spdlog::level::info;
    else if (level >= 10) spd_level = spdlog::level::debug;
    else spd_level = spdlog::level::trace;

    logger_->set_level(spd_level);
}

void Logger::set_pattern(const std::string& pattern) {
    logger_->set_pattern(pattern);
}

void Logger::log(int level, const std::string& msg) {
    spdlog::level::level_enum spd_level = spdlog::level::info;
    if (level >= 50) spd_level = spdlog::level::critical;
    else if (level >= 40) spd_level = spdlog::level::err;
    else if (level >= 30) spd_level = spdlog::level::warn;
    else if (level >= 20) spd_level = spdlog::level::info;
    else if (level >= 10) spd_level = spdlog::level::debug;
    else spd_level = spdlog::level::trace;

    logger_->log(spd_level, msg);
}

void Logger::flush() {
    logger_->flush();
}

std::string Logger::get_name() const {
    return logger_->name();
}
