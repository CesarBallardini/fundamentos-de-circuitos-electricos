function problema_3_57()
  % Problema 3.57 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un resistor desconocido.
  % Un solo lazo: V2 = 4k io, V1 = 100 − V2 y R ∥ 3k = V1/io (figura 3.102).
  io = 18e-3;   % A
  V2 = 4e3*io;
  V1 = 100 - V2;
  r_par = V1/io;   % R en paralelo con 3 kΩ
  printf('R = %.6g kΩ\n', 1/(1/r_par - 1/3e3)/1e3);
  printf('V1 = %.6g V\n', V1);
  printf('V2 = %.6g V\n', V2);
end
