// Exhaust the 6-term supports of the 2^6 model. Compile with -std=c++17 -O3.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
using Label=array<int,6>;
using Group=bitset<1024>;
using Row=array<int,12>;
using Costs=array<int,6>;
struct Table {
 vector<Costs> costs;
 map<Costs,int> minimum;
};
unordered_map<Group,Table> tables;
vector<Label> labels;
int weights[90],ph[90][1024],permute[720][90];
long long num[7],cover[7],burn[7],accepted=0,residues=0;
long long choose(int n,int j){long long s=1;for(int i=1;i<=j;i++)s=s*(n+1-i)/i;return s;}
int norm(int i){i=min(i,8-i);return i*i;}
// Independent cardinality test. Diagonalize over Z/8 with both row and
// column operations. A diagonal of valuation v gives 2^v kernel choices.
long long smith(vector<Row> rows){
 long long result=1;
 for(int j=0;j<12;j++){
  int v=8,ii=-1,jj=-1;
  for(int i=j;i<(int)rows.size();i++)for(int k=j;k<12;k++){
   int d=gcd(rows[i][k],8);
   if(d<v){v=d;ii=i;jj=k;}
  }
  result*=v;
  if(ii<0)continue;
  swap(rows[j],rows[ii]);
  for(auto& row:rows)swap(row[j],row[jj]);
  int u=rows[j][j]/v;
  for(int i=j+1;i<(int)rows.size();i++){
   int c=rows[i][j]/v*u;
   for(int k=j;k<12;k++)rows[i][k]=(rows[i][k]+512-c*rows[j][k])%8;
   assert(rows[i][j]==0);
  }
  // Subtract multiples of the pivot column. Only the pivot row changes.
  for(int k=j+1;k<12;k++){assert(rows[j][k]%v==0);rows[j][k]=0;}
 }
 return result;
}
vector<int> current;
void direct(const Row& x){
 for(int i:current){
  int r=x[0],s=x[1];
  for(int j=1;j<=5;j++,i/=4){
   int a=x[2*j],b=x[2*j+1];
   switch(i%4){
    case 0:r+=a;s+=b;break;
    case 1:r-=b;s+=a;break;
    case 2:r-=a;s-=b;break;
    case 3:r+=b;s-=a;break;
   }
  }
  assert(r%8==0&&s%8==0);
 }
}
void solutions(const array<Row,12>& a,int i,Row& x,Table& t){
 if(i<0){
  direct(x);++residues;Costs q;
  for(int k=0;k<6;k++){
   q[k]=norm(x[2*k])+norm(x[2*k+1]);if(q[k]==0)q[k]=64;
  }
  // The overall phase does not affect the coordinate costs.
  t.costs.push_back(q);
  return;
 }
 int b=0;
 for(int j=i+1;j<12;j++)b+=x[j]*a[i][j];
 for(int k=0;k<8;k++)if((b+k*a[i][i])%8==0){
  x[i]=k;solutions(a,i-1,x,t);
 }
}
void compute(const Group& g,Table& t){
 current.clear();vector<Row> rows;const int roots[4]={1,0,-1,0};
 for(int i=0;i<1024;i++)if(g[i]){current.push_back(i);
  for(int offset=0;offset<=1;offset++){
   Row w={};int h=4*i;
   for(int j=0;j<6;j++,h/=4){
    w[2*j]=(8+roots[(offset+4-(h%4))%4])%8;
    w[2*j+1]=(8+roots[(offset+3-(h%4))%4])%8;
   }
   rows.push_back(w);
  }
 }
 long long want=smith(rows);
 array<Row,12> a={};
 for(int j=0;j<12;j++){
  int v=8,idx=-1;
  for(int i=0;i<(int)rows.size();i++){
   int d=gcd(rows[i][j],8);if(d<v){idx=i;v=d;if(v==1)break;}
  }
  if(idx<0)continue;
  a[j]=rows[idx];swap(rows[idx],rows.back());rows.pop_back();
  int h=1;while((h*a[j][j])%8!=v)h+=2;
  for(int k=j;k<12;k++)a[j][k]=a[j][k]*h%8;
  for(auto &w:rows)if(w[j]){
   int c=w[j]/v;
   for(int k=j;k<12;k++)w[k]=(w[k]+64-c*a[j][k])%8;
  }
 }
 for(auto& w:rows)for(int i:w)assert(!i);
 Row x={};solutions(a,11,x,t);assert((long long)t.costs.size()==want);
 sort(t.costs.begin(),t.costs.end());
 t.costs.erase(unique(t.costs.begin(),t.costs.end()),t.costs.end());
}
void test(const Label& s,long long orbit){
 Group g;
 for(int i=0;i<1024;i++){
  int idx=0;
  for(int j=5;j>=1;j--)idx=idx*4+((ph[s[j]][i]-ph[s[0]][i]+4)%4);
  g.set(idx);
 }
 auto& table=tables[g];if(table.costs.empty())compute(g,table);
 Costs wt;
 for(int j=0;j<6;j++)wt[j]=weights[s[j]];
 auto &m=table.minimum[wt];
 if(!m){
  m=100000;
  for(auto& c:table.costs)m=min(m,inner_product(c.begin(),c.end(),wt.begin(),0));
 }
 assert(m%64==0);
 if(m<=64*26){
  for(int x:s)cout<<x<<" ";
  cout<<orbit<<" "<<g.count()<<" "<<m/64<<"\n";accepted++;
 }
}
void descend(Label s,int n){
 for(int k=n?s[n-1]+1:0;k<90;k++){
  s[n]=k;int fixed=0;
  for(auto& p:permute){
   int y[6];for(int j=0;j<=n;j++)y[j]=p[s[j]];
   for(int j=1;j<=n;j++)for(int l=j;l>0&&y[l]<y[l-1];l--)swap(y[l],y[l-1]);
   int cmp=0;
   for(int j=0;j<=n;j++)if(y[j]!=s[j]){cmp=y[j]-s[j];break;}
   if(cmp<0){fixed=0;break;}
   fixed+=(cmp==0);
  }
  if(!fixed)continue;
  assert(720%fixed==0);
  num[n+1]++;cover[n+1]+=720/fixed;
  if(n==5)test(s,720/fixed);else descend(s,n+1);
 }
}
int main(){
 for(int i=0;i<729;i++){
  int z=i;Label a;
  for(int j=5;j>=0;j--){a[j]=1+z%3;z/=3;}
  if(accumulate(a.begin(),a.end(),0)==10)labels.push_back(a);
 }
 assert(labels.size()==90);
 for(int j=0;j<90;j++){
  weights[j]=1<<(6-count(labels[j].begin(),labels[j].end(),2)/2);
  for(int p=0;p<1024;p++){
   int h=0,w=p;
   for(int i=0;i<5;i++,w/=4)h+=(w%4)*labels[j][i];
   ph[j][p]=h%4;
  }
 }
 Label p={0,1,2,3,4,5};int k=0;
 do{
  auto& perm=permute[k++];
  for(int i=0;i<90;i++){
   Label x;for(int j=0;j<6;j++)x[j]=labels[i][p[j]];
   perm[i]=lower_bound(labels.begin(),labels.end(),x)-labels.begin();
   assert(perm[i]<90&&labels[perm[i]]==x);
  }
  long long ways[7]={1};bool used[90]={};
  for(int i=0;i<90;i++)if(!used[i]){
   int len=0;
   for(int j=i;!used[j];j=perm[j]){used[j]=true;len++;}
   for(int s=6;s>=len;s--)ways[s]+=ways[s-len];
  }
  for(int i=1;i<=6;i++)burn[i]+=ways[i];
 }while(next_permutation(p.begin(),p.end()));
 assert(k==720);
 descend({},0);
 for(int i=1;i<=6;i++){
  cerr<<i<<" terms: "<<num[i]<<" orbits, "<<cover[i]<<" labeled supports\n";
  assert(burn[i]==720*num[i]&&cover[i]==choose(90,i));
 }
 cerr<<"Groups "<<tables.size()<<" residues "<<residues<<" eligible orbits "<<accepted<<"\n";
}
