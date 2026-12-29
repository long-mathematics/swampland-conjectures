// Supplementary direct Taylor audit. Input: ranks.txt on stdin and
// pair-sets.txt as the sole argument. No use of the span decompositions.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <vector>
using namespace std;

using Quad=array<long long,4>; // 1,z,z^2,z^3
using Index=array<int,6>;
using Poly=map<Index,Quad>;
const Quad nil{};
const Index origin{};
vector<Index> quartics, labels;
vector<array<int,3>> pairs;

void accumulate_product(Quad& v,const Quad& x,const Quad& y,int scale) {
    for (int i=0; i<4; ++i) if (x[i])
        for (int j=0; j<4; ++j) if (y[j]) {
            v[(i+j)%4]+=(i+j<4?scale:-scale)*x[i]*y[j];
        }
}

void prepare() {
    for (int n=0; n<15625; ++n) {
        Index m;
        int l=n;
        for (int &j:m) {j=l%5; l/=5;}
        if (accumulate(m.begin(),m.end(),0)==4) {
            quartics.push_back(m);
            if (*max_element(m.begin(),m.end())<=2) labels.push_back(m);
        }
    }
    sort(labels.begin(),labels.end(),[](auto &a,auto &b) {
        int d=count(a.begin(),a.end(),1),e=count(b.begin(),b.end(),1);
        return d!=e ? d<e : a<b;
    });
    for (int i=0; i<6; ++i) for (int j=i+1; j<6; ++j)
        for (int k=0; k<4; ++k) pairs.push_back({i,j,k});
    assert(labels.size()==90 && quartics.size()==126 && pairs.size()==60);
}

Poly curve(vector<int> keys) {
    Poly p={{origin,{1,0,0,0}}};
    for (int key:keys) {
        auto [i,j,k]=pairs.at(key);
        // x_i - z^(-1-2k) x_j
        Quad h{};
        int phase=(11-2*k)%8;
        h[phase%4]=phase<4?1:-1;
        Poly next;
        for (auto &[m,c]:p) {
            Index u=m,v=m;
            ++u[i]; ++v[j];
            for (int a=0; a<4; ++a) next[u][a]+=c[a];
            accumulate_product(next[v],c,h,1);
        }
        p=move(next);
    }
    Index aux{};
    bool found=false;
    for (auto &[m,c]:p) if (c!=nil && *max_element(m.begin(),m.end())<=2) {
        int n=4-keys.size();
        for (int i=0; i<6; ++i) {aux[i]=min(n,2-m[i]); n-=aux[i];}
        assert(n==0);
        found=true;
        break;
    }
    assert(found);
    Poly t;
    for (auto &[m,c]:p) if (c!=nil) {
        Index r=m;
        for (int j=0; j<6; ++j) r[j]+=aux[j];
        t[r]=c;
    }
    return t;
}

int index_of(const Index& m) {
    int r=0;
    for (int j:m) r=4*r+(j%4);
    return r;
}

void check(const Poly& t,const string& line) {
    Quad L[2][4096]={};
    istringstream in(line);
    int rank,size,q,u,j;
    char sep;
    in>>rank>>size>>q;
    assert(in && q<=23);
    while (in>>u>>sep>>j) {
        --j;
        assert(sep==':' && j>=0 && j<180);
        Index a=labels[j%90];
        int phase=count(a.begin(),a.end(),1)/2+(j>=90?2:0);
        int f=(8-phase)%8;
        L[1][index_of(a)][f%4]+=f<4?u:-u;
        for (auto &v:a) v=2-v;
        L[0][index_of(a)][phase%4]+=phase<4?u:-u;
    }
    // Through order 5 the coefficient 1-norm of t^n is at most
    // 16^5. The moment numerator has at most 5 factors below 25,
    // and a flux component has magnitude <=4.
    Poly power={{origin,{1,0,0,0}}};
    for (int n=1; n<=5; ++n) {
        Poly next;
        for (auto &[m,c]:power) for (auto &[d,w]:t) {
            Index r=m;
            for (int j=0; j<6; ++j) r[j]+=d[j];
            accumulate_product(next[r],c,w,1);
        }
        power=move(next);
        auto evaluate=[&](int a,const Index& delta) {
            Quad sum{};
            for (auto &[m,c]:power) {
                Index r=m;
                for (int j=0; j<6; ++j) r[j]+=delta[j];
                const Quad& v=L[a][index_of(r)];
                if (v==nil) continue;
                int scale=1;
                for (int j:r) for (; j>=4; j-=4) scale*=j-3;
                // Each surviving term has the same number of Gamma
                // recurrences, so one common power of four is omitted.
                accumulate_product(sum,c,v,scale);
            }
            assert(sum==nil);
        };
        evaluate(0,origin);
        evaluate(1,origin);
        for (auto &d:quartics) evaluate(0,d);
    }
}

int main(int argc,char**argv) {
    assert(argc==2);
    prepare();
    ifstream file(argv[1]);
    vector<string> lines;
    string s;
    while (getline(cin,s)) lines.push_back(s);
    int n=0;
    while (getline(file,s)) {
        istringstream g(s);
        int id,j;
        g>>id;
        assert(g);
        vector<int> keys;
        while (g>>j) keys.push_back(j);
        assert(!keys.empty() && keys.size()<=4);
        check(curve(keys),lines.at(id));
        ++n;
    }
    assert(n==10738);
    cout<<n<<" direct checks through fifth order on all quartic derivatives.\n";
}
