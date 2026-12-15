function problema_3_29()
  % Problema 3.29 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos con conductancias.
  % LCK en los cuatro nodos, G v = i (figura 3.78).
  A = [1 + 2 + 1, -1,        0,     -1;           % nodo V1
       -1,        2 + 1 + 4, -4,    0;            % nodo V2
       0,         -4,        1 + 4, -1;           % nodo V3
       -1,        0,         -1,    1 + 1 + 3];   % nodo V4
  b = [-5; 0; 6; 2];
  x = A \ b;
  V1 = x(1); V2 = x(2); V3 = x(3); V4 = x(4);
  printf('V1 = %.6g V\n', V1);
  printf('V2 = %.6g V\n', V2);
  printf('V3 = %.6g V\n', V3);
  printf('V4 = %.6g V\n', V4);
end
