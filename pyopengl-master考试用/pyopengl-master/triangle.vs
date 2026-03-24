
#version 330
  
layout (location = 0) in vec2 in_Pos;
layout (location = 1) in vec3 in_Color;
layout (location = 2) in vec2 in_offset;
    
out vec3 out_Color;
    
void main()
{
     gl_Position = vec4(in_Pos.x*0.1+in_offset.x, in_Pos.y*0.1+in_offset.y, 0, 1.0);
        
     out_Color = in_Color;
}