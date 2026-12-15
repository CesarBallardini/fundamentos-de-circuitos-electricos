function problema_1_17()
  % Problema 1.17 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia del elemento 3 en un circuito de cinco elementos.
  % Figura 1.28: conservación de la potencia, p1 + p2 + p3 + p4 + p5 = 0.
  conocidas = [-250, 60, 45, 30];   % p1, p2, p4, p5, W
  printf('p3 = %.6g W\n', -sum(conocidas));
end
