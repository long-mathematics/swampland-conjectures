#include <cstdio>
#include <algorithm>
constexpr int n=3878,p=1009;
int a[n][n],iv[p];
int main(){
 if(fread(a,4,n*n,stdin)!=n*n)return 1;
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)iv[i]=j;
 int h=0;
 for(int j=0;j<n;j++){
  if(j%512==0)for(int i=h;i<n;i++)for(int k=j;k<n;k++)a[i][k]%=p;
  int r=h;while(r<n&&a[r][j]%p==0)r++;
  if(r==n)continue;
  if(r!=h)std::swap(a[r],a[h]);
  int v=a[h][j]%p;
  for(int k=j;k<n;k++)a[h][k]=(a[h][k]%p)*iv[v]%p;
  for(int i=h+1;i<n;i++){
   int f=p-a[i][j]%p;if(f==p)continue;
   for(int k=j;k<n;k++)a[i][k]+=f*a[h][k];
  }
  h++;
 }
 printf("%d\n",h);
}
