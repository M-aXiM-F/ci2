#include "ala.pov"

background {
color rgb <0.6, 0.7, 0.9>
}

camera {
location <0,0,-15>
look_at <0,0,0>
}

light_source {
<20,20,-30> color White
}


#declare R=8; 
#declare I=0;
#while (I<5)
  object {
    mol_0
    translate mol_0_center
    translate <R*cos(radians(72*I)), R*sin(radians(72*I)), 0>
  }
  #declare I = I + 1;

#end

#end
