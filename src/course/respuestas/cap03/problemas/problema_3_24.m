function problema_3_24()
  % Problema 3.24 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): cuatro nodos y dos fuentes de corriente.
  % LCK en A, M y B; el nodo C queda fijado por los 2 A (figura 3.73).
  A = [1 + 1/8, 0,         -1/8;               % nodo A: vA/1 + (vA − vB)/8 − 4 = 0
       0,       1/2 + 1/4, -1/4;               % nodo M: 4 + vM/2 + (vM − vB)/4 = 0
       -1/8,    -1/4,      1/8 + 1/4 + 1/2];   % nodo B: ... + 2 = 0
  b = [4; -4; -2];
  x = A \ b;
  vA = x(1); vM = x(2); vB = x(3);
  printf('Vo = %.6g V\n', vA - vB);
end
