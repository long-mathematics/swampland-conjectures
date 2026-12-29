// Verify all the Hessian ranks over Q(zeta_8). Uses the original full
// phase grid (last phase zero by homogeneity) for the period check.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

using Label = array<int,6>;
using Flux = vector<array<int,3>>; // zero-based index, real and imaginary parts of u
using ll = long long;
Label labels[90];
int degree[90], phaseGrid[1024][90];
vector<pair<int,int>> edges[90];

void init() {
    vector<pair<int,Label>> v;
    for (int j=0; j<729; ++j) {
        int z=j;
        Label a;
        for (int &h:a) { h=z%3; z/=3; }
        if (accumulate(a.begin(),a.end(),0)==4)
            v.emplace_back(count(a.begin(),a.end(),1)/2,a);
    }
    sort(v.begin(),v.end());
    assert(v.size()==90);
    for (int i=0; i<90; ++i) {
        labels[i]=v[i].second;
        degree[i]=v[i].first;
        for (int j=0; j<1024; ++j) {
            int z=j,s=0;
            for (int a:labels[i]) { s+=a*(z%4); z/=4; }
            phaseGrid[j][i]=s%4;
        }
    }
    // Check a+b+c=(2,2,2,2,2,2) in the shifted labels.
    for (int i=0; i<90; ++i) {
        for (int j=0; j<90; ++j) for (int k=0; k<90; ++k) {
            bool ok=true;
            for (int t=0; t<6; ++t)
                ok &= labels[i][t]+labels[j][t]+labels[k][t]==2;
            if (ok) edges[i].emplace_back(j,k);
        }
        assert(edges[i].size()+2<=38);
    }
}

void verify(const Flux& v,int charge) {
    int q=0;
    vector<array<int,3>> amps;
    for (auto [i,x,y]:v) {
        q+=x*x+y*y;
        // (1+i)^(t/2) u, so all sums must be multiples of 8
        for (int j=0; j<degree[i]; ++j) { int a=x; x-=y; y+=a; }
        amps.push_back({i,x,y});
    }
    assert(q==charge);
    for (int j=0; j<1024; ++j) {
        int a=0,b=0;
        for (auto [i,x,y]:amps) {
            int s=phaseGrid[j][i];
            if (s&1) { swap(x,y); x=-x; }
            if (s&2) { x=-x; y=-y; }
            a+=x; b+=y;
        }
        assert(a%8==0 && b%8==0);
    }
}

template<int p>
int power(int x,int n) {
    ll z=1;
    while (n) {
        if (n&1) z=z*x%p;
        x=ll(x)*x%p;
        n>>=1;
    }
    return int(z);
}

template<int p>
int rank_at(const Flux& v,int u) {
    // u is an eighth root, i maps to u^2. The two types of entries
    // are zeta^(t/2) u_alpha and its complex conjugate.
    int m[91][91]={};
    int root[8];
    for (int j=0; j<8; ++j) root[j]=power<p>(u,j);
    assert(root[4]==p-1);
    for (auto [i,a,b]:v) {
        int d=degree[i];
        int t=(ll(a)*root[d]+ll(b)*root[d+2])%p;
        int s=(ll(a)*root[(8-d)%8]+ll(b)*root[6-d])%p;
        for (auto [j,k]:edges[i]) m[j][k]=t;
        m[i][90]=m[90][i]=s;
    }
    int r=0;
    for (int k=0; k<91; ++k) {
        int h=r;
        while (h<91 && !m[h][k]) ++h;
        if (h==91) continue;
        if (h!=r) swap(m[h],m[r]);
        int a=power<p>(m[r][k],p-2);
        for (int j=k+1; j<91; ++j) m[r][j]=ll(m[r][j])*a%p;
        for (int i=r+1; i<91; ++i) if (int b=m[i][k])
            for (int j=k+1; j<91; ++j)
                m[i][j]=(m[i][j]-ll(b)*m[r][j])%p;
        ++r;
    }
    return r;
}

template<int p,int u>
int check_prime(const Flux& v) {
    static_assert((1<<30)<p && p<(1<<30)+200);
    static const bool prime=[](){
        for (int j=2; j*j<=p; ++j) assert(p%j);
        return true;
    }();
    assert(prime);
    int r=0;
    for (int i:{1,3,5,7}) r=max(r,rank_at<p>(v,power<p>(u,i)));
    return r;
}

int exact_rank(const Flux& v) {
    return max({check_prime<1073741833,301175838>(v),
                check_prime<1073741857,440913690>(v),
                check_prime<1073741953,785438105>(v),
                check_prime<1073741969,56119300>(v),
                check_prime<1073741993,108001555>(v)});
}

int main() {
    init();
    int n=0;
    string line;
    while (getline(cin,line)) {
        istringstream f(line);
        int size,q,a,b,w[180]={};
        char c;
        f>>size>>q;
        assert(f && q>0 && q<=40);
        assert(q<=23 ? size>0 : size==0);
        while (f>>a) {
            f>>c>>b;
            assert(f && c==':' && b>0 && b<=180 && a && abs(a)<=6);
            assert(w[b-1]==0);
            w[b-1]=a;
        }
        assert(f.eof());
        Flux v;
        for (int i=0; i<90; ++i)
            if (w[i] || w[i+90]) v.push_back({i,w[i],w[i+90]});
        verify(v,q);
        // For the separate witnesses at charges 24 through 40 it
        // suffices to show that one reduction is nonsingular.
        int r=q<=23 ? exact_rank(v) : check_prime<1073741833,301175838>(v);
        assert(q<=23 || r==91);
        cout<<r<<" "<<line<<"\n";
        ++n;
    }
    cout.flush();
    assert(cin.eof() && cout);
    cerr<<"Verified periods and ranks for "<<n<<" nonzero fluxes.\n";
}
