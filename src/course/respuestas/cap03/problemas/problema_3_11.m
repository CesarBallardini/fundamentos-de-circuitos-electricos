function problema_3_11()
  % Problema 3.11 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tensión de nodo y potencias.
  % LCK en Vo con vT = −12 V; p = v^2/R (figura 3.60).
  vo = (36/1 - 12/4) / (1 + 1/2 + 1/4);   % LCK en Vo
  printf('vo = %.6g V\n', vo);
  printf('p 1 Ω = %.6g W\n', (36 - vo)^2/1);
  printf('p 2 Ω = %.6g W\n', vo^2/2);
  printf('p 4 Ω = %.6g W\n', (vo + 12)^2/4);
end
