function problema_3_75()
  % Problema 3.75 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.58 en ngspice.
  % LCK en P y Q con vC = 120 V; las corrientes de lazo son las de los arcos de 30 Ω (figura 3.103).
  A = [1/30 + 1/30 + 1/10, -1/30;                 % nodo P
       -1/30,              1/30 + 1/30 + 1/10];   % nodo Q
  b = [120/10; 120/10];
  x = A \ b;
  vP = x(1); vQ = x(2);
  printf('i1 = %.6g A\n', -vP/30);
  printf('i2 = %.6g A\n', round(((vP - vQ)/30) * 1e12) / 1e12 + 0);
  printf('i3 = %.6g A\n', vQ/30);
end
