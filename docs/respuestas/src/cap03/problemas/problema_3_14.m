function problema_3_14()
  % Problema 3.14 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos nodos con una fuente de corriente entre ellos.
  % LCK en A y en B, con vC = −20 V (figura 3.63).
  A = [1 + 1/2, -1/2;               % nodo A
       -1/2,    1/2 + 1/4 + 1/8];   % nodo B
  b = [40 - 5; 5 - 20/8];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('vo = %.6g V\n', vB);
end
