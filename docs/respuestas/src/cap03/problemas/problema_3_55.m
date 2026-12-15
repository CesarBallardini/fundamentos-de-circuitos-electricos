function problema_3_55()
  % Problema 3.55 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un rectángulo con diagonales, por nodos.
  % vBL = 8 V, supernodo TL–TR y LCK en X (figura 3.100).
  vBL = 8;   % fuente de 8 V
  A = [1/6,  1/2, -1/6;               % supernodo TL–TR: entran 4 A, salen 1 A
       -1/6, 0,   1/6 + 1/12 + 1/4;   % nodo X: entra 1 A
       1,    -1,  0];                 % fuente de 10 V: vTL − vTR = 10
  b = [4 - 1; 1 + vBL/12; 10];
  x = A \ b;
  vTL = x(1); vTR = x(2); vX = x(3);
  printf('I1 = %.6g A\n', (vX - vTL)/6);
  printf('I2 = %.6g A\n', round(((vX - vBL)/12) * 1e12) / 1e12 + 0);
  printf('I3 = %.6g A\n', vX/4);
end
