function problema_3_13()
  % Problema 3.13 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una rama con fuente de tensión entre dos nodos.
  % LCK en v1 y v2; la rama serie lleva (v1 − v2 − 2)/2 (figura 3.62).
  A = [1/8 + 1/2, -1/2;         % nodo v1
       -1/2,      1/4 + 1/2];   % nodo v2
  b = [1; 3 - 1];
  x = A \ b;
  v1 = x(1); v2 = x(2);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
end
