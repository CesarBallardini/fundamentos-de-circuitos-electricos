function problema_3_23()
  % Problema 3.23 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con una fuente controlada.
  % LCK en A y en el supernodo B–C con vB − vC = 2Vo (figura 3.72).
  A = [1 + 1/2 + 1/4, -1/4, 0;      % nodo A: (vA − 30)/1 + vA/2 + (vA − vB)/4 = 0
       -1/4,          1/4,  1/16;   % supernodo B–C: (vB − vA)/4 + vC/16 − 3 = 0
       -2,            1,    -1];    % fuente controlada: vB − vC = 2vA
  b = [30; 3; 0];
  x = A \ b;
  vA = x(1); vB = x(2); vC = x(3);
  printf('vo = %.6g V\n', vA);
end
