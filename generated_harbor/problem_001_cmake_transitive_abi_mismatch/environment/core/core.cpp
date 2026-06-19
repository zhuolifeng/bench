#include "core.h"

std::string encode_user(const std::string& name) {
#ifdef CORE_LEGACY_ABI
    return "v1:" + name;
#else
    return "v2:" + name;
#endif
}
