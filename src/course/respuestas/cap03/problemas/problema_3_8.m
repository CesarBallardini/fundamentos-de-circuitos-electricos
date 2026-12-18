function problema_3_8()
  % Problema 3.8 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de tensión controlada.
  % LCK en A y en B con vC = 4vo (figura 3.57).
  A = [1/2 + 1/3,  -1/3;             % nodo A
       -1/3 - 4/5, 1/3 + 1 + 1/5];   % nodo B, con vC = 4vA
  b = [0; 3];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('vo = %.6g V\n', vA);
end
