// Exact upper certificates for sections.md. Compile with assertions enabled.
// g++ -std=c++17 -O2 sections.cpp -o check-sections
#include "support.hpp"

void mixed() {
    enumerate();
    assert(upper.size()==76);
    // No vertical E. If there is an 80 claim its site lowers the slope.
    auto plain = make_unique<Search<1>>(251,10);
    auto anchor = make_unique<Search<1>>(25,1);
    assert(plain->roots({}).maximum(false)<=0);
    assert(anchor->roots({80}).maximum(false)<=0);
    for (auto& [p,y] : upper) {
        int r = (!p.empty() && p[0]==80) ? 250 : 251;
        assert(193*(290-r)>10*(244+y));
    }
    // With a vertical E at least one such support is present.
    map<Profile,int> best;
    for (int r : {265,268,271,273,275}) {
        auto tables = make_unique<Search<1>>(r,10);
        for (auto& [p,y] : upper) {
            auto bounds = tables->roots(p);
            assert(bounds.maximum(false)<=0);
            int C = bounds.maximum(true);
            if (C<=0)
                best[p] = max(best[p],193*(290-r)-10*(244+y)-C);
        }
    }
    int checked=0, margin=1000000000;
    for (auto& [p,y] : upper) {
        if (p==Profile{80} || p==Profile{80,80}) continue;
        assert(best[p]>0);
        margin = min(margin,best[p]);
        ++checked;
    }
    assert(checked==74 && margin==171);
    cout << nprofiles << " profiles, 76 prefixes. 74 mixed checks, minimum gap "
         << margin << "/10.\n";
}

void exceptions() {
    auto tables = make_unique<Search<12>>(53,2);
    for (int e : {1,2}) {
        auto values = tables->roots(Profile(e,80));
        cout << e << " E claim(s), score without and with a vertical E\n";
        for (int j = 0; j<24; ++j) cout << values.val[j] << (j%12==11 ? '\n' : ' ');
        if (e==1) {
            assert(values.maximum(true)==0 && values.maximum(false)<=-53);
            for (int j=1; j<12; ++j) assert(values.val[12+j]<=-53);
            continue;
        }
        assert(values.maximum(true)==-443 && values.maximum(false)==-53);
        for (int j=0; j<12; ++j) {
            if (j!=1) assert(values.val[j]<=-106);
            if (j!=0 && j!=11) assert(values.val[12+j]<=-549);
        }
        assert(values.val[12]==-496 && values.val[23]==-443);
    }
    auto exact = tables->two_E_at_distance(24);
    assert(exact.val[23]<=-549);
    cout << "Two E claims at distance 24, residue 11 with vertical E: "
         << exact.val[23] << "\n";
}

int main() {
    mixed();
    exceptions();
}
