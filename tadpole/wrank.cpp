#include <cstdio>
#include <algorithm>
constexpr int n=3878,p=1009;
int a[n][n],iv[p];
int main(){
 if(fread(a,4,n*n,fopen("weightmat","rb"))!=n*n)return 1;
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)iv[i]=j;
 int det=1;
 for(int j=0;j<n;j++){
  if(j%512==0)for(int i=j;i<n;i++)for(int k=j;k<n;k++)a[i][k]%=p;
  int r=j;while(r<n&&a[r][j]%p==0)r++;
  if(r==n){printf("singular %d\n",j);return 2;}
  if(r!=j){std::swap(a[r],a[j]);det=p-det;}
  int v=a[j][j]%p;det=det*v%p;
  for(int k=j;k<n;k++)a[j][k]=(a[j][k]%p)*iv[v]%p;
  for(int i=j+1;i<n;i++){
   int f=p-a[i][j]%p;if(f==p)continue;
   for(int k=j;k<n;k++)a[i][k]+=f*a[j][k];
  }
 }
 printf("determinant mod %d = %d\n",p,det);return det!=593;
}
