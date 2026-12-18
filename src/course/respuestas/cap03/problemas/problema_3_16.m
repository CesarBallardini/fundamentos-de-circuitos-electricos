function problema_3_16()
  % Problema 3.16 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias y un supernodo controlado.
  % v3 = 13 V; supernodo v1–v2 con v1 − v2 = 2vo = 2v2 (figura 3.65).
  v3 = 13;   % fuente de 13 V
  A = [1 + 2, 4 + 8;   % supernodo v1–v2
       1,     -3];     % fuente controlada: v1 − v2 = 2v2
  b = [2 + (2 + 8)*v3; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
