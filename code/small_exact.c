// Exhaustive determination: does J(2k,k) have a resolving set of size m?  (k<=5)
// Uses: Sym(2k) is vertex-transitive on J(2k,k) -> first landmark fixed to {0..k-1};
//       a landmark A and its complement give the same information (|S∩A^c| = k-|S∩A|) -> one representative per complementary pair.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,k,m,NV; unsigned sub[1000]; int NR; unsigned rep[600];
unsigned char P[600][1000];
int chosen[16]; long long tested=0; int found=0;
static int check(void){
    static int stamp[1<<20]; static int cur=0; cur++;
    for(int s=0;s<NV;s++){ int key=0; for(int i=0;i<m;i++) key=key*(k+1)+P[chosen[i]][s]; if(stamp[key]==cur) return 0; stamp[key]=cur; }
    return 1;
}
static void rec(int depth,int start){
    if(found) return;
    if(depth==m){ tested++; if(check()){ found=1; printf("  resolving set found:"); for(int i=0;i<m;i++){ printf(" {"); for(int b=0;b<n;b++) if(rep[chosen[i]]>>b&1) printf("%d",b); printf("}"); } printf("\n"); } return; }
    for(int a=start;a<NR;a++){ chosen[depth]=a; rec(depth+1,a+1); }
}
int main(int argc,char**argv){
    k=atoi(argv[1]); m=atoi(argv[2]); n=2*k; NV=0; NR=0;
    for(unsigned s=0;s<(1u<<n);s++) if(__builtin_popcount(s)==k){ sub[NV++]=s; if(s&1) rep[NR++]=s; }  // reps contain element 0
    // put {0..k-1} first
    for(int i=0;i<NR;i++) if(rep[i]==(1u<<k)-1){ unsigned t=rep[0]; rep[0]=rep[i]; rep[i]=t; }
    for(int a=0;a<NR;a++) for(int s=0;s<NV;s++) P[a][s]=__builtin_popcount(rep[a]&sub[s]);
    chosen[0]=0; rec(1,1);
    printf("J(%d,%d): %d vertices; resolving set of size %d exists: %s   (%lld candidate families tested)\n",n,k,NV,m,found?"YES":"NO",tested);
    return 0;
}
