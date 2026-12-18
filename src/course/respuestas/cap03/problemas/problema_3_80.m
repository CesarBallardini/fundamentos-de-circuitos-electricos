function problema_3_80()
  % Problema 3.80 (Alexander y Sadiku, 3.ª ed., sección 3.8): cuatro nodos con una fuente controlada.
  % v3 = 20 V; v2 − v3 = 6Io = −3v4; LCK en v1 y v4 (figura 3.120).
  v3 = 20;   % fuente de 20 V
  A = [1/10, -1/10, 0;          % nodo v1: entran 8 A
       0,    1,     3;          % fuente controlada: v2 − v3 = 6Io = −3v4
       0,    0,     1/2 + 1];   % nodo v4: salen 8 A
  b = [8; v3; -8];
  x = A \ b;
  v1 = x(1); v2 = x(2); v4 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
