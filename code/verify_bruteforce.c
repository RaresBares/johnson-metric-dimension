// Brute-force verification that a family of m k-subsets of {0..n-1} is a resolving set of the Johnson graph J(n,k):
// distance d(S,A) = k - |S ∩ A|; the family resolves iff the vectors (|S∩A_1|,...,|S∩A_m|) are pairwise distinct over all k-subsets S.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static void radix_sort(uint64_t *a, uint64_t *tmp, size_t N){
    for(int pass=0; pass<8; pass++){
        size_t cnt[257]; memset(cnt,0,sizeof(cnt));
        int sh=pass*8;
        for(size_t i=0;i<N;i++) cnt[((a[i]>>sh)&255)+1]++;
        for(int i=0;i<256;i++) cnt[i+1]+=cnt[i];
        for(size_t i=0;i<N;i++) tmp[cnt[(a[i]>>sh)&255]++]=a[i];
        uint64_t *t=a; a=tmp; tmp=t;
    }
}
int main(int argc,char**argv){
    if(argc<2){fprintf(stderr,"usage: %s file\n",argv[0]);return 2;}
    FILE*f=fopen(argv[1],"r"); int n,k,m;
    if(fscanf(f,"%d %d %d",&n,&k,&m)!=3) return 2;
    uint64_t A[64];
    for(int i=0;i<m;i++){ A[i]=0; for(int j=0;j<k;j++){int x; if(fscanf(f,"%d",&x)!=1) return 2; if(x<0||x>=n){printf("bad element\n");return 2;} if(A[i]>>x&1){printf("repeated element\n");return 2;} A[i]|=1ULL<<x;} }
    int bits=1; while((1<<bits)<=k) bits++;       // values 0..k need 'bits' bits
    if(bits*m>64){printf("encoding too wide\n");return 2;}
    // number of k-subsets
    long double c=1; for(int i=1;i<=k;i++) c=c*(n-k+i)/i;
    size_t N=(size_t)(c+0.5);
    printf("n=%d k=%d m=%d  vertices of J(n,k): %zu\n",n,k,m,N);
    uint64_t *a=malloc(N*8), *tmp=malloc(N*8); if(!a||!tmp){printf("no mem\n");return 2;}
    uint64_t S=(1ULL<<k)-1, lim=1ULL<<n; size_t cntS=0;
    while(S<lim){
        uint64_t key=0;
        for(int i=0;i<m;i++) key=(key<<bits)|(uint64_t)__builtin_popcountll(S&A[i]);
        if(cntS>=N){printf("count overflow\n");return 2;}
        a[cntS++]=key;
        uint64_t cc=S&-S, r=S+cc; S=(((r^S)>>2)/cc)|r;   // Gosper's hack: next k-subset
    }
    if(cntS!=N){printf("count mismatch %zu\n",cntS);return 2;}
    radix_sort(a,tmp,N);
    size_t dup=0; for(size_t i=1;i<N;i++) if(a[i]==a[i-1]) dup++;
    printf("enumerated %zu k-subsets; duplicate distance vectors: %zu\n",cntS,dup);
    printf(dup==0? "RESULT: RESOLVING SET of size %d (< k+1 = %d)\n":"RESULT: NOT resolving (m=%d, k+1=%d)\n",m,k+1);
    return dup!=0;
}
