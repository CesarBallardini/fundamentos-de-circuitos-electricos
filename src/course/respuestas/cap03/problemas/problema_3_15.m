function problema_3_15()
  % Problema 3.15 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias, un supernodo y potencias.
  % Supernodo L–M y LCK en R; p = G v^2 (figura 3.64).
  A = [6, 5 + 3, -3;   % supernodo L–M: 6vL + 5vM + 3(vM − vR) + 2 = 0
       0, -3,    3;    % nodo R: 3(vR − vM) − 2 − 4 = 0
       1, -1,    0];   % fuente: vL − vM = 10
  b = [-2; 2 + 4; 10];
  x = A \ b;
  vL = x(1); vM = x(2); vR = x(3);
  printf('io = %.6g A\n', 6*vL);
  printf('p 6 S = %.6g W\n', 6*vL^2);
  printf('p 5 S = %.6g W\n', 5*vM^2);
  printf('p 3 S = %.6g W\n', 3*(vM - vR)^2);
end
