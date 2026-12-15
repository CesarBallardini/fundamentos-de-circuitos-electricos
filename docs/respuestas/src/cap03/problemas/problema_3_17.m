function problema_3_17()
  % Problema 3.17 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente de corriente controlada por corriente.
  % LCK en T y en B con io = (60 − vT)/4; i1 = io (figura 3.66).
  A = [1/4 + 1/2 + 1/8, -1/2;          % nodo T
       -1/2 + 3/4,      1/2 + 1/10];   % nodo B: entra 3io = 3(60 − vT)/4
  b = [60/4; 60/10 + 3*60/4];
  x = A \ b;
  vT = x(1); vB = x(2);
  printf('i1 = %.6g A\n', (60 - vT)/4);
end
