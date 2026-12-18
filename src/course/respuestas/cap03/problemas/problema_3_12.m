function problema_3_12()
  % Problema 3.12 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de corriente controlada.
  % LCK en A y en B con Ix = vA/2 (figura 3.61).
  A = [1/10 + 1/2 + 1, -1;         % nodo A
       -1 - 4/2,       1 + 1/5];   % nodo B: entra 4Ix = 4vA/2
  b = [30/10; 0];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('Vo = %.6g V\n', vB);
end
