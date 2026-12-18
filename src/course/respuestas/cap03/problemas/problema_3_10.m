function problema_3_10()
  % Problema 3.10 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con una fuente controlada.
  % LCK en L, M y R con Io = vL/8 (figura 3.59).
  A = [1 + 1/8,  0,   -1;         % nodo L: (vL − vR)/1 + 4 + vL/8 = 0
       2/8,      1/2, 0;          % nodo M: −4 + 2Io + vM/2 = 0
       -1 - 2/8, 0,   1 + 1/4];   % nodo R: (vR − vL)/1 − 2Io + vR/4 = 0
  b = [-4; 4; 0];
  x = A \ b;
  vL = x(1); vM = x(2); vR = x(3);
  printf('Io = %.6g A\n', vL/8);
end
