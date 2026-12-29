// Scores on the minimal supports. Pipe results to joint.py.
#include "cluster_ranks.hpp"

int main() {
    enumerate();
    assert(upper.size()==76);
    for (bool noE:{false,true}) for (int a:{60,65,75,85,100,140}) {
        if (noE ? a<100 : a>100) continue;
        auto model=make_unique<Attachments<1>>(2900-a,100,false,grading(a,noE,noE));
        for (auto& [p,y]:upper) {
            auto v=model->total(p);
            // The marked bit means E, or in the no-E test a positive rank.
            cout<<noE<<" "<<a<<" "<<v.maximum(false)<<" "<<v.maximum(true);
            for (auto k:p) cout<<" "<<k;
            cout<<"\n";
        }
        // All classical charges horizontal, with no classical prices left.
        // Keep one contact on U, spending at least 10. No dedicated site
        // accepts tag 10. No ranks or rewards come from the tag itself.
        if (a==(noE ? 140 : 100)) for (int e:{1,2}) {
            Profile p(e,80);
            p.push_back(10);
            auto v=model->total(p);
            int x=v.maximum(false), z=v.maximum(true);
            assert(x<=0 && z<=0);
            assert(z<468*a-100*(244+248*e));
        }
    }
}
