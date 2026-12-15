function problema_3_20()
  % Problema 3.20 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con los tres nodos.
  % Un solo supernodo con los tres nodos (figura 3.69).
  A = [1/4, 1,  1/4;     % supernodo v1–v2–v3
       1,   0,  -1;      % fuente de 12 V: v1 − v3 = 12
       1,   -1, -2/4];   % fuente controlada: v1 − v2 = 2i = 2v3/4
  b = [0; 12; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
