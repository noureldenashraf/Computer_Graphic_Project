uniform sampler2D u_texture;
uniform vec3 u_light_dir;

varying vec2 v_texcoord;
varying vec3 v_normal;

void main()
{
    vec4 tex_color = texture2D(u_texture, v_texcoord);
    vec3 n = normalize(v_normal);
    vec3 light = normalize(u_light_dir);
    float diffuse = max(dot(n, light), 0.15);
    gl_FragColor = vec4(tex_color.rgb * diffuse, tex_color.a);
}
