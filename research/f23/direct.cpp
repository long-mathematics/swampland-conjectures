// Separate check by direct enumeration of ordered triples.
// Compile with g++ -O3 -std=c++17 direct.cpp -o direct
// The second field construction uses polynomials with no linear root.
// No large integer convolution or input point count tables.
#include <cassert>
#include <iostream>
#include <vector>
#include <array>
#include <cstdint>
#include <numeric>
using namespace std;
using i64 = int64_t;

struct Field {
    int p, e, q=1, order, c=0, d=0;
    vector<int> log, ex;
    int mod(int a) const { return (a%p+p)%p; }
    int subtract(int x,int y) const {
        int out=0;
        for(int i=1; i<q; i*=p){
            out+=mod(x%p-y%p)*i;
            x/=p;
            y/=p;
        }
        return out;
    }
    int mul(int x,int y) const {
        if(e==1) return x*y%p;
        int a[5]={};
        for(int i=0; i<e; ++i,x/=p){
            int b=y;
            for(int j=0; j<e; ++j,b/=p)
                a[i+j]+=x%p*(b%p);
        }
        for(int i=2*e-2;i>=e;--i){
            int w=mod(a[i]);
            a[i-e]-=c*w;
            a[i-e+1]-=d*w;
        }
        int z=0;
        for(int i=e-1;i>=0;--i) z=z*p+mod(a[i]);
        return z;
    }
    bool no_root(){
        for(int k=0;k<p;k++){
            int y=1;
            for(int j=0;j<e;j++) y=y*k%p;
            if((y+d*k+c)%p==0) return false;
        }
        return true;
    }
    Field(int l,int n):p(l),e(n){
        assert(e>=1 && e<=3);
        for(int i=0;i<e;i++) q*=p;
        order=q-1;
        if(e>1){
            for(int k=1; k<q; ++k){
                c=k%p;
                d=k/p%p;
                if(no_root()) break;
            }
            assert(no_root());
        }
        ex.resize(order);
        for(int g=2;g<q;g++){
            int k=0, v=1;
            do{
                ex.at(k++)=v;
                v=mul(v,g);
            }while(v!=1);
            if(k==order) break;
        }
        log.assign(q,-1);
        for(int j=0;j<order;j++){
            assert(ex[j] && log[ex[j]]==-1);
            log[ex[j]]=j;
        }
    }
    vector<int> triple(int sum) const {
        vector<int> r(order);
        // Tabulate all nonzero x,y and take z = sum-x-y, rejecting 0.
        // a-b in base p uses digitwise subtraction without carries.
        for(int x=1;x<q;x++){
            int a=subtract(sum,x), lx=log[x];
            for(int y=1;y<q;y++){
                int z=subtract(a,y);
                if(z) r[(lx+log[y]+log[z])%order]++;
            }
        }
        return r;
    }
    i64 trace(const vector<int>& h,const vector<int>& h0,int u) const {
        i64 total=0;
        for(int a=0;a<q;a++){
            int b=subtract(6%p,a);
            int shift=log[u];
            if(a) shift-=3*log[a];
            if(b) shift-=3*log[b];
            shift=(shift+7*order)%order;
            auto &s=a?h:h0;
            auto &t=b?h:h0;
            for(int j=0;j<order;j++){
                total+=i64(s[j])*t[shift];
                if(--shift<0)shift+=order;
            }
        }
        return total - ((((i64(q)-5)*q+10)*q-10)*q+5);
    }
};

int main(){
    // Inputs are one triple per line in the form prime degree u_mod_prime.
    int p,n,u;
    while(cin>>p>>n>>u){
        assert(5<=p && p<=1000 && u>1 && u<p);
        assert((n==3 && p<=31) || (n==2 && p<=173) || n==1);
        Field f(p,n);
        auto h=f.triple(1), h0=f.triple(0);
        cout<<p<<" "<<n<<" "<<u<<" "<<f.trace(h,h0,u)<<endl;
    }
}
