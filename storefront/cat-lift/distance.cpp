// Static mesh separation or near-contact to 20 microns. Query with translated second BVH.
#define CONTACT_LIB
#include "support.cpp"
struct Gap {
 double best=1e25;
 V a={},b={};
 int ta=-1,tb=-1;long long hits=0;
 void update(const V &x,const V &y,int i,int j){
  double dd=(x-y).sq();if(dd<best){best=dd;a=x;b=y;ta=i;tb=j;}
 }
};
double clip(double x){return max(0.,min(x,1.));}
V closest(V a,V b,V c,V p){
 V u=b-a,v=c-a,w=p-a;
 double d1=w.dot(u),d2=w.dot(v);
 if(d1<=0.&&d2<=0.)return a;
 double d3=(p-b).dot(u),d4=(p-b).dot(v);
 if(d3>=0.&&d4<=d3)return b;
 double r=d1*d4-d3*d2;
 if(r<=0.&&d1>=0.&&d3<=0.)return a+u*(d1/(d1-d3));
 double d5=(p-c).dot(u),d6=(p-c).dot(v);
 if(d6>=0.&&d5<=d6)return c;
 double s=d5*d2-d1*d6;
 if(s<=0.&&d2>=0.&&d6<=0.)return a+v*(d2/(d2-d6));
 double t=d3*d6-d5*d4;
 if(t<=0.&&d4>=d3&&d5>=d6)return b+(c-b)*((d4-d3)/((d4-d3)+(d5-d6)));
 double f=1./(r+s+t);return a+u*(s*f)+v*(r*f);
}
double dist2(const Box&a,const Box&b,V t){
 double total=0;
 for(int i=0;i<3;++i){double d=max(0.,max(b.lo[i]+t[i]-a.hi[i],a.lo[i]-b.hi[i]-t[i]));total+=d*d;}
 return total;
}
struct Check{
 const Surface &x,&y;
 V delta;
 Gap g;
 void test(int i,int j){
  const auto &a=x.nodes[i],&b=y.nodes[j];
  if(dist2(a.b,b.b,delta)>max(g.best,reach*reach*3))return;
  if(!a.k&&(b.k||(a.b.hi-a.b.lo).sq()>(b.b.hi-b.b.lo).sq())){
   bool left=dist2(x.nodes[a.l].b,b.b,delta)<dist2(x.nodes[a.r].b,b.b,delta);
   test(left?a.l:a.r,j);test(left?a.r:a.l,j);return;
  }
  if(!b.k){
   bool left=dist2(a.b,y.nodes[b.l].b,delta)<dist2(a.b,y.nodes[b.r].b,delta);
   test(i,left?b.l:b.r);test(i,left?b.r:b.l);return;
  }
  for(int u=a.a;u<a.a+a.k;u++)for(int v=b.a;v<b.a+b.k;v++){
   int fi=x.order[u],fj=y.order[v];
   const auto &p=x.geo[fi],&q=y.geo[fj];
   double dd=dist2(x.planes[fi].bb,y.planes[fj].bb,delta);
   if(dd>max(g.best,reach*reach*3))continue;
   V a0[3]={p.p(0),p.p(1),p.p(2)},b0[3]={q.p(0)+delta,q.p(1)+delta,q.p(2)+delta};
   if(dd<=3*reach*reach){
    Tri moved=q;
    for(int k=0;k<9;k++)moved.v[k]+=delta[k%3];
    if(together(p,moved))g.hits++;
   }
   if(dd>g.best)continue;
   for(int k=0;k<3;k++){
    g.update(closest(a0[0],a0[1],a0[2],b0[k]),b0[k],fi,fj);
    g.update(a0[k],closest(b0[0],b0[1],b0[2],a0[k]),fi,fj);
    V d=a0[(k+1)%3]-a0[k];
    for(int r=0;r<3;r++){
     V e=b0[(r+1)%3]-b0[r],w=a0[k]-b0[r];
     double A=d.sq(),B=e.sq(),C=d.dot(e),D=d.dot(w),E=e.dot(w);
     double denom=A*B-C*C;
     if(denom<1e-27)continue;
     double s=(C*E-B*D)/denom,t=(A*E-C*D)/denom;
     if(s>0.&&s<1.&&t>0.&&t<1.)g.update(a0[k]+d*s,b0[r]+e*t,fi,fj);
    }
   }
  }
 }
};
int main(int argc,char**argv){
 if(argc!=2)return 1;
 string src=argv[1],a,b;V t;
 map<string,Surface> lookup;
 auto read=[&](string key)->Surface&{
  auto&v=lookup[key];
  if(v.geo.empty()){
   v.read(src+"/"+key+".flat");v.prepare();if(v.zero||v.nodes.empty())throw runtime_error(key+" contains a degenerate triangle");
  }
  return v;
 };
 cout<<setprecision(12);
 while(cin>>a>>b>>t.x>>t.y>>t.z){
  if(a=="-"){lookup.clear();continue;}
  Check k{read(a),read(b),t};k.test(0,0);
  const Gap &h=k.g;cout<<sqrt(h.best)<<","<<h.hits<<","<<h.a<<","<<h.b<<","<<k.x.geo.at(h.ta).object<<","<<k.y.geo.at(h.tb).object<<"\n";
 }
}
