#include <pybind11/pybind11.h>
#include "logger.h"

namespace py = pybind11;

PYBIND11_MODULE(fastlog_core, m) {
    m.doc() = "Fast logger C++ core powered by spdlog";

    py::class_<Logger>(m, "Logger")
        .def(py::init<const std::string&, const std::string&, bool, int, bool>())
        .def("set_level", &Logger::set_level)
        .def("set_pattern", &Logger::set_pattern)
        .def("log", &Logger::log)
        .def("flush", &Logger::flush);
}