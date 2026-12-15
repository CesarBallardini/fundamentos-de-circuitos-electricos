function problema_3_93()
  % Problema 3.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): el circuito del ejemplo 3.11, a mano.
  % LCK en A y en B; la rama de 2 Ω lleva (vA + 2vB)/2 de A a B (figura 3.34).
  A = [1/4 + 1/2 + 1/2 + 1, 2/2 - 1;                % nodo A
       -1 - 1/2,            1 + 1/8 + 1/4 - 2/2];   % nodo B
  b = [24/4; 0];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('i1 = %.6g A\n', vA/2);
  printf('i2 = %.6g A\n', vB/8);
  printf('i3 = %.6g A\n', vB/4);
end
