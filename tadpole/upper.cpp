#include <cstdio>
#include <algorithm>
constexpr int n=426;
int a[n][432],c[n][n][4],iv[10000];
int main(){
 if(fread(c,4,4*n*n,stdin)!=4*n*n)return 1;
 int p,u;
 while(fread(&p,4,1,stdin)&&fread(&u,4,1,stdin)){
  iv[1]=1;for(int i=2;i<p;i++)iv[i]=p-(p/i)*iv[p%i]%p;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
   int v=0;for(int k=3;k>=0;k--)v=(v*u+c[i][j][k])%p;
   a[i][j]=(v+p)%p;
  }
  int h=0;
  for(int j=0;j<n;j++){
   if(j%16==0)for(int i=h;i<n;i++)for(int k=j;k<n;k++)a[i][k]%=p;
   int r=h;while(r<n&&a[r][j]%p==0)r++;
   if(r==n)continue;
   if(r!=h)std::swap(a[r],a[h]);
   int v=iv[a[h][j]%p];
   for(int k=j;k<n;k++)a[h][k]=(a[h][k]%p)*v%p;
   for(int i=h+1;i<n;i++){
    int f=p-a[i][j]%p;if(f==p)continue;
    for(int k=j;k<n;k++)a[i][k]+=f*a[h][k];
   }
   h++;
  }
  printf("%d\n",h);
 }
}
