/* W17-ENDPOINTS.md, section 4. SU(2) Yang-Mills energy on R^2 x (T^2/Z3).
 * Transverse open N_T x N_T square lattice, internal periodic N x N triangular
 * lattice with three link directions, so the Z3 symmetry is exact. Links outside
 * a disc are frozen at the flat vacuum with one unit of winding of the coroot.
 * EPS = 1 Wilson, 0 tree-level improved, -1 over-improved (hep-lat/9309009).
 * Energy unit: one instanton on the covering plane, so a fivebrane pair has E = 2.
 *
 *   gcc -O3 -march=native -ffast-math -o tube w17_tube_lattice.c -lm
 *   ./tube N N_T r0 noise mode sweeps EPS seed [K EPS2]
 * Set VONLY=1 in the environment for the classes with trivial Wilson character.
 * mode 0: minimise inside radius r0.  mode 1: then release.
 * mode 2: release for K sweeps with EPS, then continue with EPS2.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a,b,c,d;}Q; // a+i(b,c,d).sigma
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a-(x.c*y.d-x.d*y.c), x.a*y.c+x.c*y.a-(x.d*y.b-x.b*y.d), x.a*y.d+x.d*y.a-(x.b*y.c-x.c*y.b)};return r;}
static inline Q dg(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q nrm(Q x){double n=1/sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);Q r={x.a*n,x.b*n,x.c*n,x.d*n};return r;}
static inline void add(Q*s,Q x,double w){s->a+=w*x.a;s->b+=w*x.b;s->c+=w*x.c;s->d+=w*x.d;}
int NT,N;double cen;Q*U,*W,*W2;double V0,wT,wM,wR;static int VONLY=0; /* 1: trivial Wilson character, equal local phases */
#define SITE(x,y,p,q) ((((x)*NT+(y))*N+(p))*N+(q))
static const int DX[5]={1,0,0,0,0},DY[5]={0,1,0,0,0},DP[5]={0,0,1,0,-1},DQ[5]={0,0,0,1,-1};
static inline int md(int a){a%=N;return a<0?a+N:a;}
#define L(x,y,p,q,m) U[5*SITE(x,y,md(p),md(q))+(m)]
static Q ph(double t){Q r={cos(t),0,0,sin(t)};return r;}

static double EPS=1; typedef struct{int len;signed char st[8];double w;}Loop; // steps: +(m+1) or -(m+1)
Loop LP[64];int nL=0; typedef struct{int len;signed char st[7];double w;}Path; Path PT[5][512];int nP[5];
static void addloop(int*st,int n,double w){LP[nL].len=n;LP[nL].w=w;for(int i=0;i<n;i++)LP[nL].st[i]=st[i];nL++;}
void build(){double c1=(4-EPS)/3,c2=(EPS-1)/48;for(int k=1;k<=2;k++){double c=k==1?c1:c2;if(c==0)continue;
  for(int m=0;m<2;m++)for(int n=m+1;n<5;n++){int st[8],j=0;for(int i=0;i<k;i++)st[j++]=m+1;for(int i=0;i<k;i++)st[j++]=n+1;for(int i=0;i<k;i++)st[j++]=-(m+1);for(int i=0;i<k;i++)st[j++]=-(n+1);addloop(st,j,c*(n<2?wT:wM));}
  int o[2][3]={{3,4,5},{3,5,4}};for(int t=0;t<2;t++){int st[8],j=0;for(int l=0;l<3;l++)for(int i=0;i<k;i++)st[j++]=o[t][l];addloop(st,j,c*wR);}}
 for(int l=0;l<nL;l++)for(int i=0;i<LP[l].len;i++){int s0=LP[l].st[i],m=abs(s0)-1,n=LP[l].len;Path*P=&PT[m][nP[m]++];P->len=n-1;P->w=LP[l].w;
   for(int j=1;j<n;j++)P->st[j-1]= s0>0?LP[l].st[(i+j)%n]:-LP[l].st[((i-j)%n+n)%n];}}
static inline int walk(int x,int y,int p,int q,const signed char*st,int n,Q*out){Q r={1,0,0,0};
 for(int i=0;i<n;i++){int s0=st[i],m=abs(s0)-1;if(s0>0){ if(x+DX[m]>=NT||y+DY[m]>=NT)return 0; r=mul(r,L(x,y,p,q,m));x+=DX[m];y+=DY[m];p+=DP[m];q+=DQ[m];}
  else{x-=DX[m];y-=DY[m];p-=DP[m];q-=DQ[m];if(x<0||y<0)return 0;r=mul(r,dg(L(x,y,p,q,m)));}}
 *out=r;return 1;}
Q staple(int x,int y,int p,int q,int m){Q s={0,0,0,0},r;for(int i=0;i<nP[m];i++)if(walk(x+DX[m],y+DY[m],p+DP[m],q+DQ[m],PT[m][i].st,PT[m][i].len,&r))add(&s,r,PT[m][i].w);return s;}
double emax;
double energy(double*rad,double*ntop){double E=0,R=0;emax=0;for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){double e=0;Q P;
  for(int l=0;l<nL;l++)if(walk(x,y,p,q,LP[l].st,LP[l].len,&P))e+=LP[l].w*(1-P.a);
  E+=e;if(e>emax)emax=e;R+=e*((x-cen)*(x-cen)+(y-cen)*(y-cen));}*rad=sqrt(fabs(R/(E+1e-300)));return E/(8*M_PI*M_PI);}
int in(int x,int y,double rho){return (x-cen)*(x-cen)+(y-cen)*(y-cen)<=rho*rho;}
void sweep(double rho,double om){for(int x=0;x<NT;x++)for(int y=0;y<NT;y++){ if(!in(x,y,rho))continue;
 for(int p=0;p<N;p++)for(int q=0;q<N;q++)for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m];if(x1>=NT||y1>=NT||!in(x1,y1,rho))continue;
  Q s=staple(x,y,p,q,m);double k=s.a*s.a+s.b*s.b+s.c*s.c+s.d*s.d;if(k<1e-24)continue;Q t=nrm(dg(s));Q u=L(x,y,p,q,m);
  Q z={u.a+om*(t.a-u.a),u.b+om*(t.b-u.b),u.c+om*(t.c-u.c),u.d+om*(t.d-u.d)};L(x,y,p,q,m)=nrm(z);}}}
void rot(Q*A,Q*B){ // B = T A
 for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){int p1=md(-q),q1=md(p-q);
  for(int m=0;m<5;m++){int mm=m<2?m:2+(m-1)%3;Q u=A[5*SITE(x,y,p,q)+m];
   int xx=x,yy=y;(void)xx;(void)yy;
   double l0=2*M_PI*p1/N,l1=2*M_PI*(p1+DP[mm])/N;if(VONLY)l0=l1=2*M_PI/3;
   B[5*SITE(x,y,p1,q1)+mm]=mul(mul(ph(l0),u),ph(-l1));}}}
double sym(int apply){size_t n=(size_t)NT*NT*N*N*5;rot(U,W);double d=0;for(size_t i=0;i<n;i++){d=fmax(d,fabs(U[i].a-W[i].a)+fabs(U[i].b-W[i].b)+fabs(U[i].c-W[i].c)+fabs(U[i].d-W[i].d));}
 if(apply){rot(W,W2);for(size_t i=0;i<n;i++){Q s=U[i];add(&s,W[i],1);add(&s,W2[i],1);U[i]=nrm(s);}}return d;}
void init(double r0,double eps){double th[3]={-2*M_PI/3/N,-2*M_PI/3/N,4*M_PI/3/N};if(VONLY)th[0]=th[1]=th[2]=0;
 for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){
  for(int m=0;m<2;m++){double X=x-cen,Y=y-cen,X1=X+DX[m],Y1=Y+DY[m];double t=X*Y1-X1*Y,c=X*X1+Y*Y1;double dphi=atan2(t,c);
   double xm=(X+X1)/2,ym=(Y+Y1)/2,r2=xm*xm+ym*ym;double f=r2<r0*r0?r2/(r0*r0):1;L(x,y,p,q,m)=ph(f*dphi);}
  for(int m=2;m<5;m++)L(x,y,p,q,m)=ph(th[m-2]);
  if(eps>0&&in(x,y,r0-0.5))for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m];if(x1>=NT||y1>=NT||!in(x1,y1,r0-0.5))continue;Q z={1,eps*(drand48()-.5),eps*(drand48()-.5),eps*(drand48()-.5)};L(x,y,p,q,m)=nrm(mul(nrm(z),L(x,y,p,q,m)));}}
 if(eps>0)sym(1);}
int main(int c,char**v){VONLY=getenv("VONLY")!=NULL;N=atoi(v[1]);NT=atoi(v[2]);double r0=atof(v[3]),eps=atof(v[4]);int mode=atoi(v[5]);int ns=atoi(v[6]);cen=(NT-1)/2.0;
 size_t n=(size_t)NT*NT*N*N*5;U=malloc(n*sizeof(Q));W=malloc(n*sizeof(Q));W2=malloc(n*sizeof(Q));V0=sqrt(3)/2;wT=4*V0;wM=4*V0*2/3;wR=4*V0*.5*16/3;srand48(c>8?atoi(v[8]):7);EPS=c>7?atof(v[7]):1;build();
 init(r0,0);double r,z;double E=energy(&r,&z);double A=N*N*sqrt(3)/2;printf("N=%d NT=%d A=%.1f abelian solenoid r0=%.1f E=%.4f (continuum uniform A/S=%.4f) symdev=%.1e\n",N,NT,A,r0,E,A/(M_PI*r0*r0),sym(0));
 init(r0,eps);
 int k;double Eold=1e9;for(k=0;k<ns;k++){sweep(r0,1.0);if(k%10==9)sym(1);if(k%50==49){E=energy(&r,&z);printf("  disc sweep %d E=%.4f rms=%.2f emax=%.3f\n",k+1,E,r,emax);fflush(stdout);if(Eold-E<1e-5*E){k++;break;}Eold=E;}}
 E=energy(&r,&z);printf("min in disc r0=%.1f: sweeps=%d E=%.4f rms=%.2f emax=%.3f\n",r0,k,E,r,emax);fflush(stdout);
 if(mode==2){int K=atoi(v[9]);double e2=atof(v[10]);double rho=cen-2;for(k=0;k<K;k++){sweep(rho,1.0);if(k%5==4)sym(1);}
  E=energy(&r,&z);printf("released %d sweeps at eps=%.0f: E=%.4f rms=%.2f emax=%.3f\n",K,EPS,E,r,emax);
  nL=0;memset(nP,0,sizeof nP);EPS=e2;build();E=energy(&r,&z);printf("switch to eps=%.1f: E=%.4f rms=%.2f emax=%.3f\n",EPS,E,r,emax);fflush(stdout);
  for(k=0;k<ns;k++){sweep(rho,1.0);if(k%5==4)sym(1);if(k==9||k==29||k%75==74){E=energy(&r,&z);printf("  sweep %d E=%.4f rms=%.2f emax=%.3f\n",k+1,E,r,emax);fflush(stdout);if(E<1e-4)break;}}}
 if(mode==1){double rho=cen-2;for(k=0;k<ns;k++){sweep(rho,1.0);if(k%10==9)sym(1);if(k<10||k==20||k==50||k%100==99){E=energy(&r,&z);printf("release rho=%.1f sweep=%d E=%.4f rms=%.2f emax=%.3f\n",rho,k+1,E,r,emax);fflush(stdout);}}}
}
