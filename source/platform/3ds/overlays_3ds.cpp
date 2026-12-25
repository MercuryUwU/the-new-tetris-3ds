// The New Tetris is one code section (no overlays): the runtime's entry copy
// puts it in memory and this gives the runtime its function table.
#include <cstdint>
#include <iterator>

#include "recomp.h"
#include "funcs.h"
#include "librecomp/overlays.hpp"
#include "recomp_overlays.inl"

void tnt_register_overlays() {
    recomp::overlays::register_overlays({section_table, num_sections, num_sections},
                                        {overlay_sections_by_index, std::size(overlay_sections_by_index)});
}

void tnt_on_init(uint8_t*, recomp_context*) {}
