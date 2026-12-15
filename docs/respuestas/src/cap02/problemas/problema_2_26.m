function problema_2_26()
  % Problema 2.26 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): cuatro resistores en paralelo.
  % v = 16 io común a los cuatro resistores; ix = suma de v/R; p = v ix (figura 2.90).
  v = 2 * 16;                  % tensión común, V
  ix = sum(v ./ [2 4 8 16]);
  printf('ix = %.6g A\n', ix);
  printf('p total = %.6g W\n', v * ix);
end
