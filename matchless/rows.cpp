#include <cstdint>
// Exact count of matchless boards. See README.md for the recurrence.
// g++ -O3 -std=c++17 rows.cpp -o rows
#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
#include <iomanip>
#include <cstdlib>
#include <stdexcept>
#include <unordered_map>
using namespace std;
using U=uint64_t;
// Nonnegative integer with four base-10^15 limbs. For q<=6 and at most
// 64 cells the total is <=6^64. Each multiplier is <=6!=720, so the
// temporary sum fits in 64 bits. Carry out of the top limb is checked.
struct Number{
  static constexpr U base=1000000000000000ULL;
  U v[4]={};
  void add(const Number& b,int factor=1){
    U carry=0;
    for(int i=0;i<4;i++){
      U z=v[i]+b.v[i]*factor+carry;
      carry=z/base;
      v[i]=z%base;
    }
    if(carry) throw overflow_error("precision exceeded");
  }
};
ostream& operator<<(ostream& os,const Number &n){
  int i=3;
  while(i&&n.v[i]==0)--i;
  os<<n.v[i];
  while(i-->0)os<<setfill('0')<<setw(15)<<n.v[i];
  return os;
}
struct Row{
  array<int,8> label;
  int used, classes, multiplicity;
};
struct Solver{
 int w,q,h,full;
 vector<Row> rows;
 unordered_map<int,int> lookup;
 vector<Number> A,B;
 int adj[8][6]={}; // -1 if a repeated colour in upper neighbours

 Solver(int width,int height,int types):w(width),q(types),h(height),full((1<<width)-1){}
 // Enumerate first-occurrence canonical rows. used is the bit mask
 // of cells already in a horizontal equal pair.
 void first(int i,Row r,int code){
   if(i==w){
     lookup[code]=rows.size();rows.push_back(r);return;
   }
   for(int c=0;c<min(q,r.classes+1);c++){
     Row b=r;
     b.label[i]=c;
     if(c==r.classes){b.multiplicity*=q-r.classes;b.classes++;}
     if(i&&r.label[i-1]==c){
       if((r.used>>(i-1))&1)continue;
       b.used|=3<<(i-1);
     }
     first(i+1,b,(code<<3)+c);
   }
 }
 // Append a lower row, starting with the colors named in upper row r.
 // demand = upper cells paired down. used = lower cells already paired.
 // rename and names canonicalize the lower row independently as it grows.
 void next(int r,int i,int prev,int demand,int used,int classes,int mult,
           int code,U rename,int names){
   if(i==w){
     int x=lookup.at(code);
     B[(x<<w)+used].add(A[(r<<w)+(full^demand)],mult);

     return;
   }
   for(int c=0;c<min(q,classes+1);c++){
     int a=adj[i][c];  // 0, one upper bit, or -1
     if(a<0 || a&demand)continue;
     int fill=used;
     if(prev==c){
       if(a || ((used>>(i-1))&1))continue;
       fill|=3<<(i-1);
     }
     if(a)fill|=1<<i;
     int lab=(rename>>(c*3))&7;
     bool fresh=!lab;
     if(fresh)lab=names+1;
     next(r,i+1,c,demand|a,fill,classes+(c==classes),
         c==classes?mult*(q-classes):mult,code*8+lab-1,
         rename|(U(lab)<<(c*3)),names+fresh);
   }
 }
 Number solve(){
   first(0,Row{{},0,0,1},0);
   A.resize(rows.size()<<w); B.resize(A.size());
   for(int r=0;r<int(rows.size());r++)
     A[(r<<w)+rows[r].used].v[0]=rows[r].multiplicity;
   for(int k=1;k<h;k++){
     fill(B.begin(),B.end(),Number{});
     for(int r=0;r<int(rows.size());r++){
       // Replace counts for exact masks by sums over all submasks.
       // Index full XOR demand then excludes all occupied demand cells.
       for(int b=1;b<=full;b*=2)for(int s=0;s<=full;s++)
         if(s&b)A[(r<<w)+s].add(A[(r<<w)+(s^b)]);
       for(int i=0;i<w;i++){
         fill(adj[i],adj[i]+6,0);
         for(int j=max(0,i-1);j<=min(w-1,i+1);j++){
           int &a=adj[i][rows[r].label[j]];
           a=(a || (rows[r].used>>j&1))?-1:1<<j;
         }
       }
       next(r,0,-1,0,0,rows[r].classes,1,0,0,0);
     }
     A.swap(B);

   }
   Number ans;for(auto &e:A)ans.add(e);return ans;
 }
};
int main(int argc,char**argv){
  if(argc==1){
    cout<<"6 6 4 "<<Solver(6,6,4).solve()<<endl;
    for(int q=1;q<=5;q++)
      cout<<"8 8 "<<q<<" "<<Solver(8,8,q).solve()<<endl;
    return 0;
  }
  if(argc==4){
    int w=atoi(argv[1]), h=atoi(argv[2]), q=atoi(argv[3]);
    if(w>=1 && w<=8 && h>=1 && h<=64/w && q>=1 && q<=6){
      cout<<w<<" "<<h<<" "<<q<<" "<<Solver(w,h,q).solve()<<endl;
      return 0;
    }
  }
  cerr<<"Usage: ./rows [width height colors] (1..8 columns, 1..6 colors, <=64 cells)\n";
  return 2;
}
