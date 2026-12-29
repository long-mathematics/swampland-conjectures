#pragma once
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
    // Tag 81 exceeds every U budget. It forces a missing vertical arm.
    if (label==81) return t==GR || t==BR || t==CR || t==CR2 || t==B0 || t==C0;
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
    Attachments(int r, int d, bool extra=false, Grading g={}): base(r,d,g), extended(extra) {}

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
        for (int label:{20,40,60,81}) {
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
