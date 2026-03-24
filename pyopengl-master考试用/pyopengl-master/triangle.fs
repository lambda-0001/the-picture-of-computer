#version 330
   
out vec4 FragColor;
in vec3  out_Color;
    
void main()
{
    FragColor = vec4(out_Color,1);
}