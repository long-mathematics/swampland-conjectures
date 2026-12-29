#pragma once
#include "../l04/placements.hpp"

inline Grading grading(int weight, bool omit=false, bool charged=false) {
    Grading g;
    g.rank_weight=weight;
    g.omit_E=omit;
    g.mark_charged=charged;
    static_assert(N==24);
    // M A S G B C D4 F D6 D7 D8 E A* GR BR CR CR2 P2 B0 C0 Q2 P3 P7 SO4
    g.ranks={0,1,2,2,3,4,4,4,6,7,7,8,1, 2, 3, 4, 4,  1, 3, 4, 0, 1, 7, 8};
    return g;
}
