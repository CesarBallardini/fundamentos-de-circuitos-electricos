function problema_3_25()
  % Problema 3.25 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos sólo con resistores.
  % LCK en los cuatro nodos, G v = i (figura 3.74).
  A = [1 + 1/20, -1,             0,                  -1/20;                 % nodo v1
       -1,       1 + 1/8 + 1/10, -1/10,              0;                     % nodo v2
       0,        -1/10,          1/10 + 1/10 + 1/20, -1/10;                 % nodo v3
       -1/20,    0,              -1/10,              1/20 + 1/10 + 1/30];   % nodo v4
  b = [4; 0; 0; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); v4 = x(4);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
