/* papers/w17-torsion-fivebranes.tex, lattice test of the size gap.
 * SU(2)_beta Yang-Mills energy on R^2 x (T_1 x R_s)/g. The plane part is that of
 * w17_tube_lattice.c. Slices in s are joined after Ns steps by the rotation T
 * combined with the a=0 holonomy, and the extra circle holonomy t0=beta.a is a
 * constant background of the s-links. The local phases are t0+f/3, so
 * delta=dist(3 t0,Z)/3 for this root. t0=0 is the earlier problem.
 * EPS=1 Wilson, 0 improved, -1 over-improved (biased towards spreading).
 * Energy unit: one instanton times the circle length, so the brane pair has E=2.
 *
 *   gcc -O3 -march=native -ffast-math -o twisted w17_twisted_tube.c -lm
 *   ./twisted N NT r0 Ns ell t0 sweeps EPS seed
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{double a,b,c,d;}Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a-(x.c*y.d-x.d*y.c), x.a*y.c+x.c*y.a-(x.d*y.b-x.b*y.d), x.a*y.d+x.d*y.a-(x.b*y.c-x.c*y.b)};return r;}
static inline Q dg(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q nrm(Q x){double n=1/sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d);Q r={x.a*n,x.b*n,x.c*n,x.d*n};return r;}
static inline void add(Q*s,Q x,double w){s->a+=w*x.a;s->b+=w*x.b;s->c+=w*x.c;s->d+=w*x.d;}
static Q ph(double t){Q r={cos(t),0,0,sin(t)};return r;}
static int NT,N,Ns;static double cen,V0,wT,wM,wR,wS[5],EPS;static size_t n4;
static Q **S,*W1; /* S[k], k=0..Ns+1: slices -1..Ns, six links per site */
#define SITE(x,y,p,q) ((((x)*NT+(y))*N+(p))*N+(q))
static const int DX[5]={1,0,0,0,0},DY[5]={0,1,0,0,0},DP[5]={0,0,1,0,-1},DQ[5]={0,0,0,1,-1};
static int MT[1024];static inline int md(int a){return MT[a+512];}
#define L(U,x,y,p,q,m) (U)[6*SITE(x,y,md(p),md(q))+(m)]
typedef struct{int len;signed char st[8];double w;}Loop;static Loop LP[64];static int nL=0;
typedef struct{int len;signed char st[7];double w;}Path;static Path PT[5][512];static int nP[5];
static void addloop(int*st,int n,double w){LP[nL].len=n;LP[nL].w=w;for(int i=0;i<n;i++)LP[nL].st[i]=st[i];nL++;}
static void build(void){nL=0;memset(nP,0,sizeof nP);double c1=(4-EPS)/3,c2=(EPS-1)/48;for(int k=1;k<=2;k++){double c=k==1?c1:c2;if(c==0)continue;
  for(int m=0;m<2;m++)for(int n=m+1;n<5;n++){int st[8],j=0;for(int i=0;i<k;i++)st[j++]=m+1;for(int i=0;i<k;i++)st[j++]=n+1;for(int i=0;i<k;i++)st[j++]=-(m+1);for(int i=0;i<k;i++)st[j++]=-(n+1);addloop(st,j,c*(n<2?wT:wM));}
  int o[2][3]={{3,4,5},{3,5,4}};for(int t=0;t<2;t++){int st[8],j=0;for(int l=0;l<3;l++)for(int i=0;i<k;i++)st[j++]=o[t][l];addloop(st,j,c*wR);}}
 for(int l=0;l<nL;l++)for(int i=0;i<LP[l].len;i++){int s0=LP[l].st[i],m=abs(s0)-1,n=LP[l].len;Path*P=&PT[m][nP[m]++];P->len=n-1;P->w=LP[l].w;
   for(int j=1;j<n;j++)P->st[j-1]= s0>0?LP[l].st[(i+j)%n]:-LP[l].st[((i-j)%n+n)%n];}}
static inline int walk(Q*U,int x,int y,int p,int q,const signed char*st,int n,Q*out){Q r={1,0,0,0};
 for(int i=0;i<n;i++){int s0=st[i],m=abs(s0)-1;if(s0>0){if(x+DX[m]>=NT||y+DY[m]>=NT)return 0;r=mul(r,L(U,x,y,p,q,m));x+=DX[m];y+=DY[m];p+=DP[m];q+=DQ[m];}
  else{x-=DX[m];y-=DY[m];p-=DP[m];q-=DQ[m];if(x<0||y<0)return 0;r=mul(r,dg(L(U,x,y,p,q,m)));}}
 *out=r;return 1;}
static inline int in(int x,int y,double rho){return (x-cen)*(x-cen)+(y-cen)*(y-cen)<=rho*rho;}
/* B=T A, as in w17_tube_lattice.c, extended to the s-link */
static void rot(Q*A,Q*B){for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){int p1=md(-q),q1=md(p-q);double l0=2*M_PI*p1/N;
  for(int m=0;m<6;m++){int mm=m<2||m==5?m:2+(m-1)%3;double l1=m==5?l0:2*M_PI*(p1+DP[mm])/N;B[6*SITE(x,y,p1,q1)+mm]=mul(mul(ph(l0),A[6*SITE(x,y,p,q)+m]),ph(-l1));}}}
static void ghosts(void){rot(S[1],S[Ns+1]);rot(S[Ns],W1);rot(W1,S[0]);} /* T^3=1 */
static double energy(double*rad,double*es,double*core){double E=0,R=0,Es=0,mx=0;for(int k=1;k<=Ns;k++){Q*U=S[k],*V=S[k+1];
  for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){double e=0;Q P;
   for(int l=0;l<nL;l++)if(walk(U,x,y,p,q,LP[l].st,LP[l].len,&P))e+=LP[l].w*(1-P.a);
   for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m];if(x1>=NT||y1>=NT)continue;
    P=mul(mul(L(U,x,y,p,q,m),L(U,x1,y1,p+DP[m],q+DQ[m],5)),mul(dg(L(V,x,y,p,q,m)),dg(L(U,x,y,p,q,5))));double z=wS[m]*(1-P.a);e+=z;Es+=z;}
   E+=e;if(e>mx)mx=e;R+=e*((x-cen)*(x-cen)+(y-cen)*(y-cen));}}
 double u=8*M_PI*M_PI*Ns;*rad=sqrt(fabs(R/(E+1e-300)));*es=Es/u;*core=mx;return E/u;}
static void relax(Q*u,Q s){double k=s.a*s.a+s.b*s.b+s.c*s.c+s.d*s.d;if(k>1e-24)*u=nrm(dg(s));}
static void sweep(double rho,int s5){for(int k=1;k<=Ns;k++){Q*U=S[k],*V=S[k+1],*B=S[k-1];
  for(int x=0;x<NT;x++)for(int y=0;y<NT;y++){if(!in(x,y,rho))continue;for(int p=0;p<N;p++)for(int q=0;q<N;q++){
   for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m];if(x1>=NT||y1>=NT||!in(x1,y1,rho))continue;Q s={0,0,0,0},r;
    for(int i=0;i<nP[m];i++)if(walk(U,x1,y1,p+DP[m],q+DQ[m],PT[m][i].st,PT[m][i].len,&r))add(&s,r,PT[m][i].w);
    if(s5){int p1=p+DP[m],q1=q+DQ[m];
     add(&s,mul(mul(L(U,x1,y1,p1,q1,5),dg(L(V,x,y,p,q,m))),dg(L(U,x,y,p,q,5))),wS[m]);
     add(&s,mul(mul(dg(L(B,x1,y1,p1,q1,5)),dg(L(B,x,y,p,q,m))),L(B,x,y,p,q,5)),wS[m]);}
    relax(&L(U,x,y,p,q,m),s);}
   if(s5){Q s={0,0,0,0};for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m],p1=p+DP[m],q1=q+DQ[m];
     if(x1<NT&&y1<NT)add(&s,mul(mul(L(V,x,y,p,q,m),dg(L(U,x1,y1,p1,q1,5))),dg(L(U,x,y,p,q,m))),wS[m]);
     x1=x-DX[m];y1=y-DY[m];p1=p-DP[m];q1=q-DQ[m];
     if(x1>=0&&y1>=0)add(&s,mul(mul(dg(L(V,x1,y1,p1,q1,m)),dg(L(U,x1,y1,p1,q1,5))),L(U,x1,y1,p1,q1,m)),wS[m]);}
    relax(&L(U,x,y,p,q,5),s);}}}
  if(k==1||k==Ns)ghosts();}}
static void project(Q*U,Q*T1,Q*T2){rot(U,T1);rot(T1,T2);for(size_t i=0;i<n4;i++){Q s=U[i];add(&s,T1[i],1);add(&s,T2[i],1);U[i]=nrm(s);}}
int main(int c,char**v){if(c<10){fprintf(stderr,"usage: N NT r0 Ns ell t0 sweeps EPS seed\n");return 1;}
 N=atoi(v[1]);NT=atoi(v[2]);double r0=atof(v[3]);Ns=atoi(v[4]);double ell=atof(v[5]),t0=atof(v[6]);int ns=atoi(v[7]);double eps1=atof(v[8]);srand48(atoi(v[9]));
 for(int i=0;i<1024;i++)MT[i]=((i-512)%N+N)%N;
 cen=(NT-1)/2.0;n4=(size_t)NT*NT*N*N*6;V0=sqrt(3)/2;wT=4*V0;wM=4*V0*2/3;wR=4*V0*.5*16/3;double b=ell/Ns;for(int m=0;m<5;m++)wS[m]=(m<2?wT:wM)/(b*b);
 S=malloc((Ns+2)*sizeof(Q*));for(int k=0;k<Ns+2;k++)S[k]=malloc(n4*sizeof(Q));W1=malloc(n4*sizeof(Q));Q*W2=malloc(n4*sizeof(Q));
 double th[3]={-2*M_PI/3/N,-2*M_PI/3/N,4*M_PI/3/N};Q*U=S[1];
 for(int x=0;x<NT;x++)for(int y=0;y<NT;y++)for(int p=0;p<N;p++)for(int q=0;q<N;q++){
  for(int m=0;m<2;m++){double X=x-cen,Y=y-cen,X1=X+DX[m],Y1=Y+DY[m],d=atan2(X*Y1-X1*Y,X*X1+Y*Y1),xm=(X+X1)/2,ym=(Y+Y1)/2,r2=xm*xm+ym*ym;L(U,x,y,p,q,m)=ph((r2<r0*r0?r2/(r0*r0):1)*d);}
  for(int m=2;m<5;m++)L(U,x,y,p,q,m)=ph(th[m-2]);L(U,x,y,p,q,5)=ph(M_PI*t0/Ns);}
 for(size_t i=0;i<n4;i++)if(i%6!=5){int x=i/6/N/N/NT,y=i/6/N/N%NT;int m=i%6;if(in(x,y,r0-.5)&&in(x+DX[m],y+DY[m],r0-.5)){Q z={1,.5*(drand48()-.5),.5*(drand48()-.5),.5*(drand48()-.5)};U[i]=nrm(mul(nrm(z),U[i]));}}
 /* stage 1: form the compact pair on one invariant slice, over-improved action */
 EPS=-1;build();project(U,W1,W2);int keep=Ns;double E,r,es,co,Eo=1e9;
 int k;Q**S0=S;(void)S0;Ns=1;for(int m=0;m<5;m++)wS[m]=0;
 for(k=0;k<3000;k++){for(int a=0;a<2;a++)memcpy(S[a*2],S[1],n4*sizeof(Q));
  Q*A=S[1];for(int x=0;x<NT;x++)for(int y=0;y<NT;y++){if(!in(x,y,r0))continue;for(int p=0;p<N;p++)for(int q=0;q<N;q++)for(int m=0;m<5;m++){int x1=x+DX[m],y1=y+DY[m];if(x1>=NT||y1>=NT||!in(x1,y1,r0))continue;Q s={0,0,0,0},w;for(int i=0;i<nP[m];i++)if(walk(A,x1,y1,p+DP[m],q+DQ[m],PT[m][i].st,PT[m][i].len,&w))add(&s,w,PT[m][i].w);relax(&L(A,x,y,p,q,m),s);}}
  if(k%10==9)project(A,W1,W2);if(k%50==49){memcpy(S[2],S[1],n4*sizeof(Q));E=energy(&r,&es,&co);if(Eo-E<1e-5*E)break;Eo=E;}}
 printf("pair formed in disc r0=%.1f after %d sweeps: E=%.4f rms=%.2f\n",r0,k+1,E,r);
 Ns=keep;for(int m=0;m<5;m++)wS[m]=(m<2?wT:wM)/(b*b);for(int a=2;a<=Ns;a++)memcpy(S[a],S[1],n4*sizeof(Q));
 EPS=eps1;build();ghosts();E=energy(&r,&es,&co);double rho=cen-2;
 printf("release: N=%d NT=%d Ns=%d ell=%.2f t0=%.4f delta=%.4f eps=%.0f rho=%.1f uniform flux E=%.3f\n",N,NT,Ns,ell,t0,fabs(3*t0-rint(3*t0))/3,EPS,rho,N*N*V0/(M_PI*rho*rho));
 printf("  sweep 0 E=%.4f twist part=%.4f rms=%.2f core=%.3f\n",E,es,r,co);fflush(stdout);
 for(k=0;k<ns;k++){sweep(rho,1);if(k==9||k==29||k%50==49){E=energy(&r,&es,&co);printf("  sweep %d E=%.4f twist part=%.4f rms=%.2f core=%.3f\n",k+1,E,es,r,co);fflush(stdout);if(E<1e-3)break;}}
}
