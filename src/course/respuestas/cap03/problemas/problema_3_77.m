function problema_3_77()
  % Problema 3.77 (Alexander y Sadiku, 3.ª ed., sección 3.8): dos nodos con una fuente controlada.
  % LCK en V1 y V2 con 2ix = V1 (figura 3.119).
  A = [1/2 + 1/5 + 1, -1/5;       % nodo V1: sale 2ix = V1
       -1/5 - 1,      1/5 + 1];   % nodo V2: entra 2ix = V1
  b = [5; -2];
  x = A \ b;
  V1 = x(1); V2 = x(2);
  printf('V1 = %.6g V\n', V1);
  printf('V2 = %.6g V\n', V2);
end
