// Mixed attachments, including charges of unrestricted positive level.
// See attachments.md for hypotheses and the proof.
#include "placements.hpp"

void mixed(bool extra=false) {
    nprofiles=0;
    upper.clear();
    auto potential=make_unique<Attachments<1>>(1237,45);
    auto value=potential->total({});
    assert(value.maximum(false)<=0 && value.maximum(true)==0);
    cout << "Vertical reward bound 1237/45 per independent direction.\n";
    enumerate({},0,0,extra);
    assert(nprofiles==192 && upper.size()==76);
    // Exclude vertical E at these two rates.
    auto plain=make_unique<Attachments<1>>(255,10);
    auto anchor=make_unique<Attachments<1>>(25,1);
    assert(plain->total({}).maximum(false)<=0);
    assert(anchor->total({80}).maximum(false)<=0);
    for (const auto& [p,y]:upper) {
        int r=(!p.empty() && p[0]==80) ? 250 : 255;
        assert(193*(290-r)>10*(244+y));
    }
    map<Profile,int> best;
    for (int r:{265,268,271,273,275}) {
        auto model=make_unique<Attachments<1>>(r,10,extra);
        for (const auto& [p,y]:upper) {
            auto scores=model->total(p);
            assert(scores.maximum(false)<=0);
            int C=scores.maximum(true);
            if (C<=0) best[p]=max(best[p],193*(290-r)-10*(244+y)-C);
        }
    }
    int checked=0, margin=1000000000;
    for (const auto& [p,y]:upper) {
        if (p==Profile{80} || p==Profile{80,80}) continue;
        assert(best[p]>0);
        margin=min(margin,best[p]);
        ++checked;
    }
    assert(checked==74 && margin==(extra?25:171));
    cout << "192 profiles. 74 mixed prefixes pass, minimum gap " << margin << "/10.\n";
}

// For junctions.md the large rank Sp/SO charges use their full
// physical current before erasure. These are numerical site tests only.
void junctions(bool extra=false) {
    for (auto [rate,den]:vector<pair<int,int>>{{53,2},{55,2}}) {
        auto model=make_unique<Attachments<1>>(rate,den,extra);
        auto check=[&](Profile p,int bound){
            auto v=model->total(p);
            assert(v.maximum(false)<=bound && v.maximum(true)<=bound);
        };
        if (rate==53) {
            check({},178);
            check({80},0);
            assert(1+(2*(244+112)+178)/5==179);
        } else {
            check({},0);
            check({40},extra?-12:-38);
            for (int x:{20,40,52,60}) check({x,40},-55);
            if (extra) assert(1+(2*(244+36)-3*12)/3==175);
            else assert(1+(2*(244+28)-3*38)/3==144);
            assert(1+(2*(244+106)-3*55)/3==179);
        }
    }
    cout << "Trivalent Sp junctions: T <= 179.\n";
}

void exceptional() {
    auto model=make_unique<Attachments<12>>(53,2);
    auto one=model->total({80}), two=model->total({80,80});
    assert(one.maximum(false)<=-53 && one.maximum(true)==0);
    assert(two.maximum(false)<=-53 && two.maximum(true)==-443);
    for (int j=0; j<12; ++j) {
        if (j!=0) assert(one.val[12+j]<=-53);
        if (j!=1) assert(two.val[j]<=-106);
        if (j!=0 && j!=11) assert(two.val[12+j]<=-549);
    }
    assert(two.val[12]<=-496 && two.val[23]<=-443);
    auto fixed=model->base.two_E_at_distance(24);
    assert(fixed.val[23]<=-549);
    cout << "Both residue checks pass. At separation 24 the residue-11 bound is "
         << fixed.val[23] << ".\n";
}

int main() {
    mixed();
    junctions();
    exceptional();
    cout << "Allowing P2 at price 40 and 4/3 extra reward per unused current unit.\n";
    mixed(true);
    assert(upper.at({80})==264 && upper.at({80,80})==501);
    junctions(true);
}
