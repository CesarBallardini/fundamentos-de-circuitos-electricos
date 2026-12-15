function problema_3_19()
  % Problema 3.19 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con fuentes de corriente.
  % LCK en v1, v2 y v3 (figura 3.68).
  A = [1/4 + 1/8 + 1/2, -1/8,            -1/2;               % nodo v1
       -1/8,            1/8 + 1/2 + 1/4, -1/4;               % nodo v2
       -1/2,            -1/4,            1/4 + 1/2 + 1/8];   % nodo v3
  b = [5 - 3; 0; 3 + 12/8];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
