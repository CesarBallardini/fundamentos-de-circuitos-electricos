function problema_3_2()
  % Problema 3.2 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos con fuentes de corriente.
  % LCK en v1 y v2 (figura 3.51).
  A = [1/10 + 1/5 + 1/2, -1/2;         % nodo v1: v1/10 + v1/5 + (v1 − v2)/2 + 6 = 0
       -1/2,             1/2 + 1/4];   % nodo v2: (v2 − v1)/2 + v2/4 − 6 − 3 = 0
  b = [-6; 6 + 3];
  x = A \ b;
  v1 = x(1); v2 = x(2);
  printf('v1 = %.6g V\n', round((v1) * 1e12) / 1e12 + 0);
  printf('v2 = %.6g V\n', v2);
end
