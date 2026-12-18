function problema_3_18()
  % Problema 3.18 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo de los nodos 1 y 3.
  % Supernodo 1–3 y LCK en el nodo 2 (figura 3.67).
  A = [1/2 + 1/4, -1/2 - 1/2, 1/2 + 1/8;   % supernodo 1–3
       -1/2,      1/2 + 1/2,  -1/2;        % nodo 2
       -1,        0,          1];          % fuente: v3 − v1 = 10
  b = [0; 5; 10];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
