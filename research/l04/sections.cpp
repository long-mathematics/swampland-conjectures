// Exact upper certificates for sections.md. Compile with assertions enabled.
// g++ -std=c++17 -O2 sections.cpp -o /tmp/check-sections && /tmp/check-sections
#ifdef NDEBUG
#error This certificate requires assertions.
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <memory>
#include <vector>
using namespace std;

struct Type {
    int b, reward, demand, current;
};
// Current units are tenths. Demand counts required incidences with the
// indicated partner types. U (-1) is handled at birth as it cannot be hit.
enum { M, A, S3, G3, B3, C3, D4, F5, D6, D7, D8, E, Astar, N };
constexpr Type type[N] = {
    {2,0,0,0}, {2,0,1,10}, {3,8,0,20}, {3,9,1,28},
    {3,11,2,35}, {3,13,3,40}, {4,28,0,40}, {5,52,0,52},
    {6,78,0,60}, {7,105,0,70}, {8,133,0,70}, {12,248,0,80}, {2,0,1,10}
};
constexpr int NEG = -100000000;
constexpr int K = 104; // states numbered 1,..,103

// A finite entry is indexed by (contains E, number of new vertices mod P).
// Every score is den * reward - rate * number of new vertices.
template<int P> struct Scores {
    int val[2*P];
    bool any;
    Scores() { clear(); }
    void clear() { fill(val, val+2*P, NEG); any = false; }
    bool offer(int i, int v) {
        assert(i >= 0 && i < 2*P && -10000000 < v && v < 10000000);
        if (v <= val[i]) return false;
        val[i] = v;
        any = true;
        return true;
    }
    bool include(const Scores& x) {
        bool changed = false;
        for (int i = 0; i < 2*P; ++i)
            if (x.val[i] != NEG) changed |= offer(i, x.val[i]);
        return changed;
    }
    bool join(const Scores& x, const Scores& y) {
        if (!x.any || !y.any) return false;
        assert(this != &x && this != &y);
        bool changed = false;
        for (int i = 0; i < 2*P; ++i) if (x.val[i] != NEG)
            for (int j = 0; j < 2*P; ++j) if (y.val[j] != NEG) {
                int z = (i+j)%P + (max(i,j) >= P ? P : 0);
                changed |= offer(z, x.val[i]+y.val[j]);
            }
        return changed;
    }
    int maximum(bool contains_E) const {
        return *max_element(val + contains_E*P, val + (1+contains_E)*P);
    }
};

struct Rule { int middle, left, right, branches; };
struct Endpoint { int t, hits, degree, less; };
using Profile = vector<int>;

template<int P> struct Search {
    using V = Scores<P>;
    using Row = array<V,K>;
    int rate, den, count = 0;
    int index[N][13][4]{};
    Endpoint state[K]{};
    vector<pair<int,int>> partitions[K];
    vector<Rule> rules;
    V empty, tip;
    Row edge[K], partial[K], ordinary;

    // t = -1 means a U. The original vertex contributes no new vertex.
    V add_vertex(const V& x, int t, bool original=false) const {
        V out;
        // The two low-rate calls concern graphs omitting E throughout.
        if (2*rate < 53*den && t==E) return out;
        int shift = original ? 0 : 1;
        int gain = (t < 0 ? 0 : den * type[t].reward) - shift*rate;
        for (int i = 0; i < 2*P; ++i) if (x.val[i] != NEG)
            out.offer((i+shift)%P + (i>=P || t==E ? P : 0), x.val[i]+gain);
        return out;
    }

    Search(int r, int d): rate(r), den(d) {
        empty.offer(0,0);
        tip = add_vertex(empty,-1);
        for (int t = 0; t < N; ++t) {
            for (int i = 0; i <= type[t].b; ++i)
                for (int j = 0; j <= type[t].demand; ++j) {
                    ++count;
                    assert(count < K);
                    index[t][i][j] = count;
                    state[count] = {t,i,j,i ? index[t][i-1][j] : 0};
                }
        }
        assert(count == K-1);
        for (int x = 1; x <= count; ++x) {
            auto [u,h,a,less] = state[x];
            if (!h && !a) ordinary[x] = empty;
            // Split into the edge following a smooth birth and all other
            // branches. One hit on the parent pays for that birth.
            for (int i = 0; i < h; ++i) for (int j = 0; j <= a; ++j)
                partitions[x].push_back({index[u][i][j],index[u][h-1-i][a-j]});
            for (int z = 1; z <= count; ++z) {
                auto [v,k,f,prev] = state[z];
                bool plain = (u==M && (v==M || v==A)) || (v==M && u==A);
                bool pair = (u==A && v==G3) || (v==A && u==G3)
                    || (u==Astar && (v==B3 || v==C3))
                    || (v==Astar && (u==B3 || u==C3));
                if (!h && !k && a==f && ((plain && !a) || (pair && a==1)))
                    edge[x][z] = empty;
                if (h==1 && k==1 && !a && !f && type[u].current+type[v].current<=80)
                    edge[x][z] = tip;
            }
        }
        for (int w = 0; w < N; ++w) {
            int h = type[w].b-1, d0 = type[w].demand;
            for (int i = 0; i <= h; ++i) for (int j = 0; i+j <= h; ++j)
                for (int a = 0; a <= d0; ++a) for (int f = 0; a+f <= d0; ++f)
                    rules.push_back({w,index[w][i][a],index[w][j][f],
                                     index[w][h-i-j][d0-a-f]});
        }
        assert(rules.size() == 329);
        close_ordinary();
    }

    // Monotone closure. Exiting only after a pass adds nothing certifies
    // the upper bounds by induction on every finite history.
    void close_ordinary() {
        for (int it = 1; ; ++it) {
            assert(it <= 100);
            bool changed = false;
            for (auto& row : partial) for (V& entry : row) entry.clear();
            for (auto [w,i,j,b] : rules) if (ordinary[b].any) {
                V value = add_vertex(ordinary[b],w);
                for (int l = 1; l <= count; ++l)
                    partial[l][j].join(edge[l][i],value);
            }
            // A subdivision spends a hit at each end and partitions the
            // middle vertex's resources between two edges and its branches.
            for (int x = 1; x <= count; ++x) if (int l = state[x].less)
                for (int j = 1; j <= count; ++j) if (partial[l][j].any)
                    for (int z = 1; z <= count; ++z) if (int r = state[z].less)
                        changed |= edge[x][z].join(partial[l][j],edge[r][j]);
            // A smooth birth has no right edge at the new vertex.
            for (int x = 1; x <= count; ++x)
                for (auto [l,b] : partitions[x]) if (ordinary[b].any) {
                    if (!state[l].hits && !state[l].degree)
                        changed |= ordinary[x].join(ordinary[b],tip);
                    for (int w = 0; w < N; ++w)
                        changed |= ordinary[x].join(partial[l][index[w][0][0]],ordinary[b]);
                }
            if (!changed) break;
        }
        for (int x = 1; x <= count; ++x) for (int z = 1; z <= count; ++z)
            for (int i = 0; i < 2*P; ++i) assert(edge[x][z].val[i]==edge[z][x].val[i]);
    }

    // One distinguished smooth branch. The indicated claims go into
    // that branch, either onto its U tip or down into the child subtree.
    Row branch(const Row& child, int claims, bool allow_tip=true) const {
        Row result;
        if (allow_tip) for (int t = 0; t < N; ++t)
            if (type[t].current+claims<=80) result[index[t][0][0]] = tip;
        for (auto [w,i,j,b] : rules)
            if (!state[j].hits && !state[j].degree && child[b].any) {
                V value = add_vertex(child[b],w);
                for (int l = 1; l <= count; ++l) result[l].join(edge[l][i],value);
            }
        return result;
    }

    // Only smooth children of multiplicity-one parents can carry claims.
    V roots(const Profile& costs) const {
        assert(costs.size() <= 3);
        int all = (1 << costs.size()) - 1;
        vector<Row> decorated(all+1);
        vector<int> price(all+1);
        decorated[0] = ordinary;
        for (int s = 1; s <= all; ++s) {
            for (size_t i = 0; i < costs.size(); ++i)
                if (s & (1<<i)) price[s] += costs[i];
            // Choose the branch carrying the lowest-indexed claim.
            // All other branches carry a proper submask.
            for (int it = 1; ; ++it) {
                assert(it <= 100);
                bool changed = false;
                for (int j = s; j; j = (j-1)&s) if (j & (s & -s)) {
                    Row single = branch(decorated[j],price[j]);
                    for (int x = 1; x <= count; ++x) for (auto [l,b] : partitions[x])
                        changed |= decorated[s][x].join(single[l],decorated[s^j][b]);
                }
                if (!changed) break;
            }
        }
        V answer;
        for (int u = 0; u < N; ++u) {
            auto [b,score,d,c] = type[u];
            answer.include(add_vertex(decorated[all][index[u][b][d]],u,true));
            // U original, so its only child remains adjacent.
            for (int j = 0; j <= all; ++j) if (price[j]+c<=80)
                answer.include(add_vertex(decorated[all^j][index[u][b-1][d]],u));
        }
        // An original U and a U child.
        for (int j = 0; j <= all; ++j)
            if (price[j]<=80 && price[all^j]<=80) answer.include(tip);
        return answer;
    }

    V two_E_at_distance(int d) const {
        assert(d >= 2);
        // One U original, followed by an M. Track the remaining d-1
        // smooth births down to the other U, with ordinary side branches.
        Row path{};
        for (int i = 1; i < d; ++i) {
            Row single = branch(path,80,i==1);
            path = Row{};
            for (int x = 1; x <= count; ++x) for (auto [l,b] : partitions[x])
                path[x].join(single[l],ordinary[b]);
        }
        return add_vertex(path[index[M][1][0]],M);
    }
};

const map<int,int> reward = {{20,11},{40,28},{52,52},{60,78},{70,133},{80,248}};
map<Profile,int> upper;
int nprofiles = 0;

void enumerate(Profile p={}, int total=0, int y=0) {
    ++nprofiles;
    Profile key(p.begin(),p.begin()+min<size_t>(p.size(),3));
    upper[key] = max(upper[key],y);
    for (auto [c,gain] : reward)
        if (total+c<=200 && (p.empty() || c<=p.back())) {
            p.push_back(c);
            enumerate(p,total+c,y+gain);
            p.pop_back();
        }
}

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
