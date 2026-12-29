// Exact rank and tensor certificate for the mixed minimal clusters.
// See clusters.md. Compile with assertions and C++17.
#include "../l04/placements.hpp"

Grading grading(int weight, bool omit=false, bool charged=false) {
    Grading g;
    g.rank_weight=weight;
    g.omit_E=omit;
    g.mark_charged=charged;
    static_assert(N==24);
    // M A S G B C D4 F D6 D7 D8 E A* GR BR CR CR2 P2 B0 C0 Q2 P3 P7 SO4
    g.ranks={0,1,2,2,3,4,4,4,6,7,7,8,1, 2, 3, 4, 4,  1, 3, 4, 0, 1, 7, 8};
    return g;
}

void ordinary() {
    enumerate();
    assert(nprofiles==192 && upper.size()==76);
    assert(upper.at({80})==248 && upper.at({80,80})==496);
    constexpr int d=600;
    map<Profile,int> noE,withE;
    for (int a:{600,650,750,767,1000,1200,1250}) {
        // At 1250 mark the presence of any positive rank instead.
        bool marked=a==1250;
        auto model=make_unique<Attachments<1>>(29*d,d,false,grading(a,a>1000,marked));
        for (auto& [p,y]:upper) {
            auto result=model->total(p);
            int x=result.maximum(false), z=result.maximum(true);
            // An offending rank forces sum of scores >= required.
            int required=277*a-(244+y)*d;
            if (x>0) continue;
            if (!marked && x<required) noE[p]=max(noE[p],required-x);
            if (a<=1000 && z<=0 && z<required)
                withE[p]=max(withE[p],required-z);
            if (marked && z<=0 && z<required)
                noE[p]=max(noE[p],required-z);
        }
    }
    int low=100000000,high=100000000;
    for (auto& [p,y]:upper) {
        assert(noE[p]>0);
        low=min(low,noE[p]);
        if (p!=Profile{80} && p!=Profile{80,80}) {
            assert(withE[p]>0);
            high=min(high,withE[p]);
        }
    }
    cout<<"76 profiles, margins without/with E in units of 1/600: "<<low<<" "<<high<<"\n";
}

void special() {
    // Score 2Y+6R-62n. The residue is R modulo 18.
    auto model=make_unique<Attachments<18>>(62,2,false,grading(6));
    for (int e:{1,2}) {
        Profile p(e,80);
        auto v=model->total(p);
        // If an extra horizontal arm occurs, one support has its
        // vertical center. Require a missing-arm vertex there only.
        p.push_back(81);
        auto tagged=model->total(p);
        int x=tagged.maximum(false), z=tagged.maximum(true);
        assert(x==(e==1 ? -286 : -510));
        assert(z==(e==1 ? -114 : -868));
        int extra=max(z,x+v.maximum(true));
        assert(6*277>2*(244+248*e)+4*192+extra);
        assert(v.maximum(false)==-62);
        assert(v.maximum(true)==(e==1 ? 0 : -482));
        for (int j=0;j<18;++j) {
            if (j!=0) assert(v.val[j]<=-180);
            if (e==1 && j!=0) assert(v.val[18+j]<=-114);
            if (e==2 && j!=10) assert(v.val[18+j]<=-782);
        }
        // Include arbitrary other supports by max-plus closure.
        Scores<18> all;
        all.offer(0,0);
        for (int i=0;;++i) {
            assert(i<100);
            auto old=all;
            if (!all.join(old,v)) break;
        }
        int best=0;
        for (int j=0;j<18;++j) {
            int score=all.val[18+j];
            if (score==NEG) continue;
            int rhs=2*(244+248*e)+4*192+score;
            for (int R=j;6*R<=rhs;R+=18)
                best=max(best,8*e+R);
        }
        cout<<e<<" external E, vertical E, no extra arms: rank <= "<<best<<"\n";
        assert(best==296);
    }
}

int main() {
    ordinary();
    special();
}
