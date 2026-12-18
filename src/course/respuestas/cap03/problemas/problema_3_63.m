function problema_3_63()
  % Problema 3.63 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos fuentes controladas, por nodos.
  % LCK en N y en T, con vU = 4ix = 0.4(50 − vT) (figura 3.107).
  vx = -3 / (1/2 + 1/4);   % LCK en N
  vT = (50/10 + 3 + vx/4 + 0.4*50/5) / (1/10 + 1/5 + 0.4/5);   % LCK en T
  printf('vx = %.6g V\n', vx);
  printf('ix = %.6g A\n', (50 - vT)/10);
end
