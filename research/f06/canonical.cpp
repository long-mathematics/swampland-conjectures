// Group the normalized vectors by the S_6 and phase actions. Recompute
// each orbit size independently and compare with the enumeration weights.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Label=array<int,6>;
using Support=vector<int>;
using Key=vector<array<int,3>>;  // zero-based position, Re, Im
using Phase=vector<unsigned char>;
int perm[720][90];
Label alpha[90];

void setup() {
    vector<pair<int,Label>> labels;
    for (int i=0; i<729; ++i) {
        Label e;
        int k=i;
        for (int &j:e) {j=k%3; k/=3;}
        if (accumulate(e.begin(),e.end(),0)==4)
            labels.emplace_back(count(e.begin(),e.end(),1),e);
    }
    sort(labels.begin(),labels.end());
    assert(labels.size()==90);
    map<Label,int> pos;
    for (int i=0; i<90; ++i) pos[alpha[i]=labels[i].second]=i;
    Label p={0,1,2,3,4,5};
    for (auto &g:perm) {
        for (int i=0; i<90; ++i) {
            Label a;
            for (int j=0; j<6; ++j) a[p[j]]=alpha[i][j];
            g[i]=pos.at(a);
        }
        next_permutation(p.begin(),p.end());
    }
    assert(is_sorted(p.begin(),p.end()));
}

void rotateBy(int &a,int &b,int k) {
    if (k&1) {swap(a,b); a=-a;}
    if (k&2) {a=-a; b=-b;}
}

struct Rotations {
    vector<pair<int,Phase>> steps;
    int order=1;
    explicit Rotations(const Support& ids) {
        int n=ids.size();
        vector<Phase> g(7,Phase(n,1));
        for (int j=0; j<6; ++j) for (int t=0; t<n; ++t)
            g[j+1][t]=alpha[ids[t]][j];
        // g spans the subgroup fixing earlier positions. At i the
        // projection has order 1, 2 or 4. Keep its kernel for the next i.
        for (int i=0; i<n; ++i) {
            int k=-1;
            for (int j=0; j<int(g.size()); ++j)
                if (g[j][i] && (k<0 || (g[j][i]&1))) k=j;
            if (k<0) continue;
            Phase u=g[k];
            g.erase(g.begin()+k);
            if (u[i]==3) for (auto &v:u) v=3*v%4;
            assert(u[i]==1 || u[i]==2);
            for (auto &r:g) {
                int d=r[i]/u[i];
                for (int j=0; j<n; ++j) r[j]=(r[j]+(4-d)*u[j])%4;
                assert(r[i]==0);
            }
            steps.emplace_back(i,u);
            order*=4/u[i];
            if (u[i]==2) {
                for (auto &v:u) v=2*v%4;
                g.push_back(u);
            }
        }
        assert(4096%order==0);
    }
    void normalize(Key& v) const {
        for (const auto &[i,u]:steps) {
            int a=v[i][1], b=v[i][2], c=0;
            while (u[i]==1 ? !(a>0 && b>=0) : !(a>0 || (a==0 && b>0))) {
                rotateBy(a,b,u[i]);
                ++c;
                assert(c<4/u[i]);
            }
            if (c) for (int j=i; j<int(v.size()); ++j)
                rotateBy(v[j][1],v[j][2],c*u[j]);
        }
    }
};

struct Orbit {
    Support ids;
    vector<int> toMin;
    unique_ptr<Rotations> group;
    void prepare(const Support& source) {
        ids=source;
        for (int h=0; h<720; ++h) {
            Support t=source;
            for (int &i:t) i=perm[h][i];
            sort(t.begin(),t.end());
            if (t<ids) {ids=t; toMin.clear();}
            if (t==ids) toMin.push_back(h);
        }
        group=make_unique<Rotations>(ids);
    }
    Key canonical(const Key& v,set<Key>* distinct=nullptr) const {
        Key best;
        for (int h:toMin) {
            Key k=v;
            for (auto &t:k) t[0]=perm[h][t[0]];
            sort(k.begin(),k.end());
            group->normalize(k);
            if (distinct) distinct->insert(k);
            if (best.empty() || k<best) best=k;
        }
        return best;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    setup();
    map<Support,Orbit> orbits;
    map<Key,long long> counts;
    int n=0;
    string line;
    while (getline(cin,line)) {
        istringstream f(line);
        int w,q,a[180]={},i,c;
        char k;
        f>>w>>q;
        assert(f && w>0 && q>0 && q<=23);
        while (f>>c) {
            f>>k>>i;
            assert(f && k==':' && i>0 && i<=180 && c && abs(c)<=4);
            assert(!a[i-1]);
            a[i-1]=c;
        }
        assert(f.eof() && inner_product(a,a+180,a,0)==q);
        Support s;
        Key v;
        for (int j=0; j<90; ++j) if (a[j] || a[j+90]) {
            s.push_back(j);
            v.push_back({j,a[j],a[j+90]});
        }
        Orbit &o=orbits[s];
        if (!o.group) o.prepare(s);
        counts[o.canonical(v)]+=w;
        ++n;
    }
    assert(cin.eof());
    long long total=0;
    for (const auto &[key,w]:counts) {
        Support s;
        int q=0;
        for (auto [i,a,b]:key) {s.push_back(i); q+=a*a+b*b;}
        Orbit &o=orbits[s];
        if (!o.group) o.prepare(s);
        set<Key> distinct;
        auto rep=o.canonical(key,&distinct);
        assert(rep==key && 720%o.toMin.size()==0);
        int size=720/o.toMin.size()*distinct.size()*o.group->order;
        assert(w==size && (720*4096)%size==0);
        total+=size;
        cout<<w<<" "<<q;
        for (auto t:key) for (int j=0; j<2; ++j)
            if (t[j+1]) cout<<" "<<t[j+1]<<":"<<t[0]+1+90*j;
        cout<<"\n";
    }
    cout.flush();
    assert(cout);
    cerr<<n<<" normalized vectors, "<<counts.size()<<" orbits, "<<total
        <<" labelled vectors\n";
}
