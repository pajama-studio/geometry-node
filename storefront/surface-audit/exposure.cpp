// Equal-depth stress test. Conservative double-sided, orthographic 80 m depth volume.
#define AUDIT_NO_MAIN
#include "find.cpp"
#include <map>
#include <sstream>
#include <unordered_map>
#include <iomanip>
using namespace std;
struct Paint{unsigned char v[3][10];};
struct Dot{double x,y,z;};
struct Sample{int a=-1,b=-1;long z=-999999999;};
struct Palette{double v[10];};
struct Result{int hits=0;int rgb=0,finish=0,norm=0;};
struct Marker{int p,q;int view;int x,y;};
constexpr int N=448;
using Key=pair<int,int>;
static inline double edge(Dot a,Dot b,double x,double y){return (b.x-a.x)*(y-a.y)-(b.y-a.y)*(x-a.x);}
Palette pigment(int i,double x,double y,const vector<Dot>&p,const vector<Paint>&paint){
 const Dot&a=p[i*3],&b=p[i*3+1],&c=p[i*3+2]; const Paint&r=paint[i];
 double z=edge(a,b,c.x,c.y);double g[3]={edge(b,c,x,y)/z,edge(c,a,x,y)/z,edge(a,b,x,y)/z};
 Palette q{};
 for(int j=0;j<3;j++)for(int h=0;h<10;h++)q.v[h]+=g[j]*(r.v[j][h]-(h>6?128:0));
 if(z<0)for(int h=7;h<10;h++)q.v[h]=-q.v[h];
 return q;
}
int main(int argc,char**argv){
 if(argc!=5)return 1;string id;
 while(cin>>id){
  auto get=[&](string where,string suffix,auto& out){
   ifstream f(where+"/"+id+suffix,ios::binary|ios::ate); if(!f)throw runtime_error(id);
   size_t n=f.tellg();f.seekg(0);out.resize(n/sizeof(out[0]));f.read((char*)out.data(),n);
  };
  Surface src;get(argv[1],".flat",src.geo);vector<Paint>paint;get(argv[2],".paint",paint);
  if(src.geo.size()!=paint.size())throw runtime_error("length");
  map<Key,int> types;string line;
  ifstream found(string(argv[3])+"/"+id+".csv");
  while(getline(found,line)){int k,a,b;sscanf(line.c_str(),"%d,%d,%d",&k,&a,&b);types[minmax(a,b)]=k;}
  vector<Dot>p(src.geo.size()*3);
  ofstream out(string(argv[4])+"/"+id+".csv");
  for(int view=0;view<9;view++){
   double az=view<4?(.25+view)*M_PI/2:(.68+view)*M_PI/2,el=view<4?.215:(view<8?.722:1.5707963267948966);
   if(getenv("UNDERSIDE"))el=-el;
   V nx={cos(az),0.,sin(az)},ny={sin(el)*sin(az),cos(el),-sin(el)*cos(az)},eye=nx.cross(ny);
   double lx=1e20,hx=-1e20,ly=1e20,hy=-1e20;
   for(int i=0;i<(int)p.size();i++){
    V a=src.geo[i/3].p(i%3);p[i]={nx.dot(a),-ny.dot(a),eye.dot(a)};
    lx=min(lx,p[i].x);hx=max(hx,p[i].x);ly=min(ly,p[i].y);hy=max(hy,p[i].y);
   }
   double s=(N-16)/max(hx-lx,hy-ly);
   for(auto&x:p){x.x=(x.x-(lx+hx)*.5)*s+N/2;x.y=(x.y-(ly+hy)*.5)*s+N/2;}
   vector<Sample> buf(N*N);
   for(int i=0;i<(int)src.geo.size();i++){
    const Dot&a=p[i*3],&b=p[i*3+1],&c=p[i*3+2];
    double d=edge(a,b,c.x,c.y);if(abs(d)<1.e-10)continue;
    int u0=max(0,int(floor(min({a.x,b.x,c.x})))),u1=min(N-1,int(floor(max({a.x,b.x,c.x}))));
    int v0=max(0,int(floor(min({a.y,b.y,c.y})))),v1=min(N-1,int(floor(max({a.y,b.y,c.y}))));
    for(int y=v0;y<=v1;y++)for(int x=u0;x<=u1;x++){
     double g=edge(a,b,x+.5,y+.5)/d,h=edge(b,c,x+.5,y+.5)/d;
     if(g<=1e-7||h<=1e-7||g+h>=.9999999)continue;
     long z=llround((g*c.z+h*a.z+(1.-h-g)*b.z)*16777215./80.);
     Sample&r=buf[N*y+x];
     if(z>r.z){r.z=z;r.a=i;r.b=i;}else if(z==r.z)r.b=i;
    }
   }
   map<Key,Result> counts;int visible=0;
   for(int i=0;i<N*N;i++){
    const Sample&r=buf[i];if(r.a<0)continue;visible++;
    if(r.a==r.b)continue;
    Key k=minmax(r.a,r.b);if(types.find(k)==types.end())continue;
    Result&m=counts[k];m.hits++;
    Palette a=pigment(r.a,i%N+.5,i/N+.5,p,paint),b=pigment(r.b,i%N+.5,i/N+.5,p,paint);
    double rgb=0,finish=0,norm=0;
    for(int z=0;z<10;z++){
     double diff=abs(a.v[z]-b.v[z]);
     if(z<3)rgb=max(rgb,diff);else if(z<7)finish=max(finish,diff);else norm+=diff*diff;
    }
    m.rgb+=rgb>=2.;m.finish+=finish>=3.;m.norm+=norm>=13.*13.;
   }
   out<<view<<",-1,-1,-1,"<<visible<<",0,0,0\n";
   for(auto&e:counts){auto&r=e.second;out<<view<<","<<types[e.first]<<","<<e.first.first<<","<<e.first.second<<","<<r.hits<<","<<r.rgb<<","<<r.finish<<","<<r.norm<<"\n";}
  }
 }
}
