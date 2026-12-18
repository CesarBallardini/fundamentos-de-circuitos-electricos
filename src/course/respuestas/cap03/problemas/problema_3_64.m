function problema_3_64()
  % Problema 3.64 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un supernodo con dos fuentes controladas.
  % LCK en A y en el supernodo B–M, con vB − vM = 4io (figura 3.108).
  A = [1/50 + 1/10 + 1/10, -1/10,             -1/10;       % nodo A
       -1/10 - 1/10 + 0.2, 1/10 + 1/40 - 0.2, 1/10;        % supernodo B–M: sale 0.2vo, entran 2 A
       -0.4,               1,                 -1 + 0.4];   % fuente controlada: vB − vM = 4(vA − vM)/10
  b = [100/50; 2; 0];
  x = A \ b;
  vA = x(1); vB = x(2); vM = x(3);
  printf('vo = %.6g V\n', vA - vB);
  printf('io = %.6g A\n', (vA - vM)/10);
end
