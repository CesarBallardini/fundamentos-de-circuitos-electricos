function problema_3_31()
  % Problema 3.31 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con dos fuentes controladas.
  % Supernodo v1–v2 con v2 − v1 = 4Io = v3 y LCK en v3; vo = v1 − v3 (figura 3.80).
  A = [1/4 + 1 - 2, 1, -1 + 2;              % supernodo v1–v2: entra 2vo = 2(v1 − v3)
       -1 + 2,      0, 1 + 1/4 + 1/2 - 2;   % nodo v3: sale 2vo
       -1,          1, -1];                 % fuente controlada: v2 − v1 = 4Io = v3
  b = [1; 10/2; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
