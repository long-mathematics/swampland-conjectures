// Enumerate the period lattice through norm 23. See README.md for the
// filtration and the weights. Input is newton.py's output on stdin.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using Mask = uint64_t;   // a block of up to 60 coordinate positions
using Bits = uint32_t;   // a system of at most 27 binary equations
using List = vector<int>;
constexpr int cap=23;
constexpr Bits pairs=(1U<<15)-1;
constexpr int N=90;
int perm[720][N], code[N], groupB[15][4];
List choicesA[64], all(720);
Bits low[2*N], high[2*N], target[N];
int real0[2*N], imag0[2*N];
array<Mask,3> kernel[40];

void setup() {
    iota(all.begin(),all.end(),0);
    for (auto &r:kernel) for (auto &v:r) cin>>v;

    // Every row tests the sum of the real and imaginary parts mod 4.
    // On the first six, also test the real part. Save the entire first
    // row for the final mod 8 test.
    int sizes[15]={};
    for (int k=0; k<21; ++k) for (int i=0; i<N; ++i) {
        int a,b;
        cin>>a>>b;
        target[i] |= (Bits(a)&1)<<k;
        if (k>=6 && (Bits(a+b)&1)) {
            assert(15<=i && i<75 && sizes[k-6]<4);
            groupB[k-6][sizes[k-6]++]=i;
        }
        for (int j:{i,i+N}) {
            int x=j==i?a:-b, y=j==i?b:a;
            auto put=[&](int bit,Bits t) {
                low[j]  |= (t&1)<<bit;
                high[j] |= ((t>>1)&1)<<bit;
            };
            put(k<6?k+15:k-6,x+y);
            if (k<6) put(k+21,x);
            if (k==0) {real0[j]=x; imag0[j]=y;}
        }
    }
    for (int n:sizes) assert(n==4);
    for (auto bits:low) assert(__builtin_popcount(bits & pairs)<=1);
    for (int &h:code) {
        h=1;
        for (int j=1; j<=6; ++j) {
            int a;
            cin>>a;
            h |= (a&1)<<j;
        }
    }
    for (auto &p:perm) for (int &v:p) cin>>v;
    assert(cin);
    for (int s=0; s<32768; ++s) {
        int h=0;
        for (int j=0; j<15; ++j) if ((s>>j)&1) h^=(low[j]>>15)&63;
        choicesA[h].push_back(s);
    }
    for (auto &v:choicesA) assert(v.size()==512);
}

// Return the stabilizer inside G if m is minimal, else an empty list.
Mask image(Mask m,int offset,int h) {
    Mask z=0;
    for (;m;m&=m-1)
        z |= Mask(1)<<(perm[h][offset+__builtin_ctzll(m)]-offset);
    return z;
}

List minimal(Mask m,int offset,const List& G) {
    List stab;
    for (int h:G) {
        Mask z=image(m,offset,h);
        if (z<m) return {};
        if (z==m) stab.push_back(h);
    }
    return stab;
}

// Independent rows of (1,alpha_1,...,alpha_6) mod 2. The corresponding
// coefficients can be given arbitrary independent quarter-turns.
struct Anchors {
    int pivot[7]={}, rank=0;
    bool add(int i) {
        int x=code[i];
        while (x) {
            int k=__builtin_ctz(x);
            if (!pivot[k]) {pivot[k]=x; ++rank; return true;}
            x^=pivot[k];
        }
        return false;
    }
};

// Binary span of columns for sign changes. paths and nulls keep track
// of the input column combinations. There are at most cap columns.
struct Basis {
    Bits row[27], path[27], nulls[cap];
    int count;
    void insert(Bits x,Bits c) {
        while (x) {
            int k=__builtin_ctz(x);
            if (!row[k]) {row[k]=x; path[k]=c; return;}
            x^=row[k];
            c^=path[k];
        }
        nulls[count++]=c;
    }
    bool solve(Bits x,Bits &c) const {
        while (x) {
            int k=__builtin_ctz(x);
            if (!row[k]) return false;
            x^=row[k];
            c^=path[k];
        }
        return true;
    }
};

bool X[N], fixedX[N], isOdd[2*N];
int odd[cap], no, extra[cap/4], ne, value[2*N];
int permWeight, weight;
Basis basis;
long long nX[cap+1], nY, nLift, nSolution, volume;

// Last two conditions, the real and imaginary parts of the top row.
void emit(int q,int a,int b) {
    if (q==0 || a%8 || b%8) return;
    ++nSolution;
    volume+=weight;
    cout<<weight<<" "<<q;
    for (int i=0; i<2*N; ++i) if (value[i]) cout<<" "<<value[i]<<":"<<i+1;
    cout<<"\n";
}

void lifts(Bits signs) {
    ++nLift;
    int q=no+4*ne;
    int r=0,s=0;
    for (int j=0; j<no; ++j) {
        int i=odd[j];
        value[i]=(signs>>j)&1?-1:1;
        r+=real0[i]*value[i];
        s+=imag0[i]*value[i];
    }
    for (int m=0; m<(1<<ne); ++m) {
        int a=r,b=s;
        for (int j=0; j<ne; ++j) {
            int i=extra[j];
            value[i]=(m>>j)&1?-2:2;
            a+=real0[i]*value[i];
            b+=imag0[i]*value[i];
        }
        emit(q,a,b);
        // A nonminimal odd lift costs 8 more, a nonzero multiple of
        // four costs 16. No combination costing 24 can occur.
        if (q+8<=cap) for (int j=0; j<no; ++j) {
            int i=odd[j], u=value[i];
            value[i]=-3*u;
            emit(q+8,a-4*real0[i]*u,b-4*imag0[i]*u);
            if (q+16<=cap) for (int k=0; k<j; ++k) {
                int t=odd[k], v=value[t];
                value[t]=-3*v;
                emit(q+16,a-4*real0[i]*u-4*real0[t]*v,b-4*imag0[i]*u-4*imag0[t]*v);
                value[t]=v;
            }
            value[i]=u;
        }
        if (q+16<=cap) for (int i=0; i<2*N; ++i) if (!value[i]) {
            value[i]=4;
            emit(q+16,a+4*real0[i],b+4*imag0[i]);
            value[i]=-4;
            emit(q+16,a-4*real0[i],b-4*imag0[i]);
            value[i]=0;
        }
    }
    for (int i=0; i<no; ++i) value[odd[i]]=0;
    for (int i=0; i<ne; ++i) value[extra[i]]=0;
}

// Choose the subset of even coordinates equal to 2 mod 4. Each can
// affect at most one of the low 15 rows. On the rows marked isolated,
// the signs of odd coordinates have no effect.
void extend(Bits rhs,int start,int left,Bits isolated) {
    Bits miss=rhs & isolated;
    if (__builtin_popcount(miss)>left) return;
    Bits c=0;
    if (!miss && basis.solve(rhs,c)) {
        lifts(c);
        for (Bits j=1; j<(1U<<basis.count); ++j) {
            c^=basis.nulls[__builtin_ctz(j)];
            lifts(c);
        }
    }
    if (left) for (int i=start; i<2*N; ++i) if (!isOdd[i]) {
        Bits t=rhs^low[i];
        if (__builtin_popcount(t & isolated)>=left) continue;
        extra[ne++]=i;
        extend(t,i+1,left-1,isolated);
        --ne;
    }
}

void signs(Bits lo,Bits hi) {
    assert(!lo);
    ++nY;
    Bits isolated=pairs;
    for (int j=0; j<no; ++j) isolated &= ~low[odd[j]];
    int left=(cap-no)/4;
    if (__builtin_popcount(hi & isolated)>left) return;
    basis=Basis{};
    Anchors a;
    bool fixedY[N]={};
    for (int j=0; j<no; ++j) {
        int i=odd[j]%N;
        if (fixedX[i]) {bool ok=a.add(i); assert(ok);}
    }
    for (int j=0; j<no; ++j) {
        int i=odd[j]%N;
        if (!X[i] && a.add(i)) fixedY[i]=true;
    }
    weight=permWeight<<(2*a.rank);
    for (int j=0; j<no; ++j) {
        int i=odd[j];
        isOdd[i]=true;
        if (!fixedX[i%N] && !fixedY[i%N]) basis.insert(low[i],1U<<j);
    }
    extend(hi,0,left,isolated);
    for (int j=0; j<no; ++j) isOdd[odd[j]]=false;
}

// Accumulate the mod 4 sum for odd coordinates initially set to +1.
void append(int i,Bits &lo,Bits &hi) {
    assert(no<cap);
    odd[no++]=i;
    hi^=high[i]^(lo & low[i]);
    lo^=low[i];
}

// For nonempty X enumerate Y by blocks. Each option records the odd
// coordinates of (Re u, Im u) in that block.
struct Option {
    int length=0;
    int position[30]={};
};
using Options=vector<Option>;
vector<Options> blocks;
int suffix[32];

void combine(int k,Bits lo,Bits hi) {
    if (k==int(blocks.size())) {signs(lo,hi); return;}
    for (const Option& v:blocks[k]) {
        if (no+v.length+suffix[k+1]>cap) break;
        Bits a=lo,b=hi;
        for (int j=0; j<v.length; ++j) append(v.position[j],a,b);
        combine(k+1,a,b);
        no-=v.length;
    }
}

bool block(const int* indices,int n,const List& patterns) {
    Options options;
    for (int m:patterns) {
        Option v;
        bool ok=true;
        for (int j=0; j<n; ++j) {
            int i=indices[j], y=(m>>j)&1;
            if (fixedX[i] && y) {ok=false; break;}
            if (X[i]^y) v.position[v.length++]=i;
            if (y) v.position[v.length++]=i+N;
        }
        if (ok && v.length<=cap) options.push_back(v);
    }
    if (options.empty()) return false;
    sort(options.begin(),options.end(),[](auto &u,auto &v){return u.length<v.length;});
    blocks.push_back(move(options));
    return true;
}

void nonzero() {
    Anchors anchors;
    Bits rhs=0;
    for (int i=0; i<N; ++i) {
        fixedX[i]=X[i] && anchors.add(i);
        if (X[i]) rhs^=target[i];
    }
    // Subtract the pair rows from the single rows to obtain equations
    // supported on A. On B each pair row selects its own group of four.
    Bits ra=rhs & 63, rb=rhs>>6;
    for (int j=0; j<15; ++j)
        if ((rb>>j)&1) ra^=(low[groupB[j][0]]>>15)&63;
    blocks.clear();
    int indices[15];
    iota(indices,indices+15,0);
    if (!block(indices,15,choicesA[ra])) return;
    for (int j=0; j<15; ++j) {
        List patterns;
        for (unsigned m=0; m<16; ++m)
            if (unsigned(__builtin_parity(m))==((rb>>j)&1)) patterns.push_back(m);
        if (!block(groupB[j],4,patterns)) return;
    }
    for (int i=75; i<N; ++i) if (!block(&i,1,{0,1})) return;
    assert(blocks.size()==31);
    suffix[31]=0;
    for (int j=30; j>=0; --j) suffix[j]=suffix[j+1]+blocks[j].front().length;
    if (suffix[0]<=cap) combine(0,0,0);
}

// X=0 makes Re u and Im u have equal parity. Use the extra permutation
// symmetry to reduce the pair (Y_A,Y_B), then take all Y_C.
void appendPair(int i,Bits &lo,Bits &hi) {
    append(i,lo,hi);
    append(i+N,lo,hi);
}

void zeroC(int start,Bits lo,Bits hi) {
    signs(lo,hi);
    if (no+2<=cap) for (int i=start; i<N; ++i) {
        Bits a=lo,b=hi;
        appendPair(i,a,b);
        zeroC(i+1,a,b);
        no-=2;
    }
}

void zeroB(int start,Mask m,Bits lo,Bits hi,const List& stab) {
    int count=0;
    for (int h:stab) {
        Mask z=image(m,15,h);
        if (z<m) {count=0; break;}
        count+=z==m;
    }
    if (count) {
        assert(720%count==0);
        permWeight=720/count;
        zeroC(75,lo,hi);
    }
    // A nonminimal prefix need not imply a nonminimal extension.
    if (no+4<=cap) for (int j=start; j<15; ++j) {
        for (int r=3; r<16; ++r) {
            if (__builtin_parity(r) || no+2*__builtin_popcount(r)>cap) continue;
            Bits a=lo,b=hi;
            int old=no;
            Mask t=m;
            for (int k=0; k<4; ++k) if ((r>>k)&1) {
                int i=groupB[j][k];
                t |= Mask(1)<<(i-15);
                appendPair(i,a,b);
            }
            zeroB(j+1,t,a,b,stab);
            no=old;
        }
    }
}

void zero() {
    fill(X,X+N,false);
    fill(fixedX,fixedX+N,false);
    for (int s:choicesA[0]) {
        if (2*__builtin_popcount(s)>cap) continue;
        List stab=minimal(s,0,all);
        if (stab.empty()) continue;
        no=0;
        Bits lo=0,hi=0;
        for (int j=0; j<15; ++j) if ((s>>j)&1) appendPair(j,lo,hi);
        zeroB(0,0,lo,hi,stab);
    }
    no=0;
}

using Word=array<Mask,3>;
vector<Word> span(int first,int end) {
    vector<Word> v(1);
    for (int j=first; j<end; ++j) {
        int n=v.size();
        for (int t=0; t<n; ++t) {
            Word w=v[t];
            for (int k=0; k<3; ++k) w[k]^=kernel[j][k];
            v.push_back(w);
        }
    }
    return v;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    setup();
    auto A=span(16,25), B=span(0,16), C=span(25,40);
    // Order X by its three unsigned binary masks, A first, C second.
    for (auto u:A) {
        Mask a=u[0];
        List ha=minimal(a,0,all);
        if (ha.empty()) continue;
        for (auto v:C) {
            Mask c=v[2];
            int cost=__builtin_popcountll(a)+__builtin_popcountll(c);
            if (cost>cap) continue;
            List hac=minimal(c,75,ha);
            if (hac.empty()) continue;
            for (const auto &t:B) {
                Mask b=u[1]^v[1]^t[1];
                int d=cost+__builtin_popcountll(b);
                if (d>cap) continue;
                int k=minimal(b,15,hac).size();
                if (!k) continue;
                ++nX[d];
                if (!d) {zero(); continue;}
                assert(720%k==0);
                permWeight=720/k;
                for (int j=0; j<15; ++j) X[j]=(a>>j)&1;
                for (int j=15; j<75; ++j) X[j]=(b>>(j-15))&1;
                for (int j=75; j<N; ++j) X[j]=(c>>(j-75))&1;
                nonzero();
                assert(!no && !ne);
            }
        }
    }
    cerr<<"X classes "<<accumulate(nX,nX+cap+1,0LL)<<" by weight";
    for (int j=0; j<=cap; ++j) if (nX[j]) cerr<<" "<<j<<":"<<nX[j];
    cerr<<"\nY cases "<<nY<<", mod 4 solutions "<<nLift
        <<", normalized vectors "<<nSolution<<", labelled vectors "<<volume<<"\n";
    cout.flush();
    assert(cout);
}
