function problema_3_27()
  % Problema 3.27 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias y una fuente controlada.
  % LCK en v1, v2 y v3 con io = 4v2 (figura 3.76).
  A = [2 + 1 + 4, -1 + 4,    -4;           % nodo v1: sale io = 4v2
       -1,        1 + 1 + 4, -1;           % nodo v2
       -4,        -1 - 4,    2 + 1 + 4];   % nodo v3: entra io = 4v2
  b = [2; 0; 4];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
