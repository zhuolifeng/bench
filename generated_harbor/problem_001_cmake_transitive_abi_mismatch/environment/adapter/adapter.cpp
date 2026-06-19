#include "adapter.h"
#include "core.h"
#include <stdexcept>

std::string render_user(const std::string& name) {
    auto encoded = encode_user(name);
    if (encoded.rfind("v2:", 0) != 0) {
        throw std::runtime_error("adapter expected modern v2 ABI payload");
    }
    return encoded + "|adapter-ok";
}
