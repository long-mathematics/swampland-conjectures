// Mixed attachments, including charges of unrestricted positive level.
// See attachments.md for hypotheses and the proof.
#include "support.hpp"

using Split = pair<Profile,Profile>;

// All assignments of a multiset of external entries to two pieces.
vector<Split> splits(const Profile& p) {
    assert(p.size()<=3);
    vector<Split> result;
    for (unsigned m=0; m<(1u<<p.size()); ++m) {
        Split x;
        for (unsigned i=0; i<p.size(); ++i)
            ((m>>i)&1 ? x.first : x.second).push_back(p[i]);
        if (find(result.begin(),result.end(),x)==result.end()) result.push_back(x);
    }
    return result;
}

int price(const Profile& p) {
    int c=0;
    for (int x:p) c+=x;
    return c;
}

// An entry can alternatively use one of these dedicated sites, at most
// one entry per site. U sites use the additive neighbor budget instead.
bool accepts(int t, int label, bool extra) {
    return (label==20 && (t==P2 || t==P3)) || (label==40 && (t==SO4 || (extra && t==P2)))
        || (label==60 && t==P7);
}

template<int P> struct Attachments {
    using V = Scores<P>;
    using Row = array<V,K>;
    struct Table { Row edges[K], partial[K], branches; };
    struct Parts { Table *left, *right; int cost; };
    Search<P,true> base;
    map<Profile,unique_ptr<Table>> cache;

    bool extended;
    Attachments(int r, int d, bool extra=false): base(r,d), extended(extra) {}

    // To add the vertex w, combine an interval and its own branches.
    // label=0 leaves w unoccupied. Otherwise one entry uses w directly.
    bool middle(Table& dest, const Parts& sources, int label) {
        bool changed=false;
        for (auto [w,i,j,b]:base.rules) {
            if (label && !accepts(w,label,extended)) continue;
            const V& list = sources.right->branches[b];
            if (!list.any) continue;
            V weight = base.add_vertex(list,w);
            for (int a=1; a<K; ++a)
                changed |= dest.partial[a][j].join(sources.left->edges[a][i],weight);
        }
        return changed;
    }

    vector<Parts> components(const Profile& p) {
        vector<Parts> out;
        for (auto& [l,r]:splits(p)) out.push_back({tables(l),tables(r),price(l)});
        return out;
    }

    Table* tables(const Profile& p) {
        if (auto it=cache.find(p); it!=cache.end()) return it->second.get();
        // Install the empty table first. Calls on p itself in components(p)
        // reference this very same growing table.
        auto& entry=cache[p];
        entry=make_unique<Table>();
        auto& d=*entry;
        if (p.empty()) {
            for (int i=1; i<K; ++i) {
                d.edges[i]=base.edge[i];
                d.partial[i]=base.partial[i];
            }
            d.branches=base.ordinary;
            return &d;
        }
        vector<Parts> parts=components(p);
        vector<pair<int,Parts>> occupied;
        for (int label:{20,40,60}) {
            Profile q=p;
            auto pos=find(q.begin(),q.end(),label);
            if (pos==q.end()) continue;
            q.erase(pos);
            for (auto x:components(q)) occupied.push_back({label,x});
        }
        // The only terminal edge program with nonempty p creates a U.
        for (int u=0; u<N; ++u) for (int v=0; v<N; ++v)
            if (price(p)+type[u].current+type[v].current<=80)
                d.edges[base.index[u][1][0]][base.index[v][1][0]]=base.tip;

        for (int it=1; ; ++it) {
            assert(it<=100);
            bool changed=false;
            for (auto x:parts) changed |= middle(d,x,0);
            for (auto [label,x]:occupied) changed |= middle(d,x,label);
            for (auto [L,R,cost]:parts) {
                for (int x=1; x<K; ++x) if (int a=base.state[x].less)
                    for (int j=1; j<K; ++j) if (L->partial[a][j].any)
                        for (int z=1; z<K; ++z) if (int b=base.state[z].less)
                            changed |= d.edges[x][z].join(L->partial[a][j],R->edges[b][j]);
                for (int x=1; x<K; ++x)
                    for (auto [l,b]:base.partitions[x]) if (R->branches[b].any) {
                        auto endpoint=base.state[l];
                        if (!endpoint.hits && !endpoint.degree
                            && cost+type[endpoint.t].current<=80)
                            changed |= d.branches[x].join(R->branches[b],base.tip);
                        for (int w=0; w<N; ++w)
                            changed |= d.branches[x].join(L->partial[l][base.index[w][0][0]],
                                                           R->branches[b]);
                    }
            }
            if (!changed) break;
        }
        for (int i=1; i<K; ++i) for (int j=1; j<K; ++j)
            for (int t=0; t<2*P; ++t) assert(d.edges[i][j].val[t]==d.edges[j][i].val[t]);
        return &d;
    }

    // Distinguished non-U vertex either original or the only child
    // of an original U. Its own direct attachment, if any, was removed.
    void root_type(V& result, int u, const Profile& p) {
        auto [b,y,d,c]=type[u];
        result.include(base.add_vertex(tables(p)->branches[base.index[u][b][d]],u,true));
        for (auto& [l,r]:splits(p)) if (price(l)+c<=80)
            result.include(base.add_vertex(tables(r)->branches[base.index[u][b-1][d]],u));
    }

    V total(const Profile& p) {
        V out;
        for (int u=0; u<N; ++u) {
            root_type(out,u,p);
            for (size_t i=0; i<p.size(); ++i) if (accepts(u,p[i],extended)) {
                Profile q=p;
                q.erase(q.begin()+i);
                root_type(out,u,q);
            }
        }
        for (auto& [l,r]:splits(p))
            if (price(l)<=80 && price(r)<=80) out.include(base.tip);
        return out;
    }
};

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
