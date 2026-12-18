function problema_3_9()
  % Problema 3.9 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): supernodo con una fuente controlada por corriente.
  % Supernodo A–B con vA − vB = 60 Ib e Ib = (24 − vA)/250 (figura 3.58).
  A = [1/250 + 1/50, 1/150;   % supernodo A–B
       1 + 60/250,   -1];     % fuente controlada: vA − vB = 60 Ib
  b = [24/250; 60*24/250];
  x = A \ b;
  vA = x(1); vB = x(2);
  printf('Ib = %.6g mA\n', (24 - vA)/250*1e3);
end
