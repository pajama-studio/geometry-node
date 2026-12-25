#include <stdint.h>
#include <math.h>
static inline double side(const float *a,const float *b,double x,double y) {
    return ((double)b[0]-a[0])*(y-a[1])-((double)b[1]-a[1])*(x-a[0]);
}
void footprint(float *xy,uint32_t *ix,int n,uint8_t *pixels,int m){
    for(int i=0;i<n;i++){
        const float *a=xy+2*ix[3*i],*b=xy+2*ix[3*i+1],*c=xy+2*ix[3*i+2];
        double area=side(a,b,c[0],c[1]);
        if(fabs(area)<1e-9)continue;
        int x0=fmax(0,floor(fmin(a[0],fmin(b[0],c[0])))),x1=fmin(m-1,ceil(fmax(a[0],fmax(b[0],c[0]))));
        int y0=fmax(0,floor(fmin(a[1],fmin(b[1],c[1])))),y1=fmin(m-1,ceil(fmax(a[1],fmax(b[1],c[1]))));
        for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
            if(pixels[m*y+x])continue;
            double e1=side(a,b,x+.5,y+.5),e2=side(b,c,x+.5,y+.5),e3=side(c,a,x+.5,y+.5);
            if((e1>=0&&e2>=0&&e3>=0)||(e1<=0&&e2<=0&&e3<=0))pixels[m*y+x]=1;
        }
    }
}
