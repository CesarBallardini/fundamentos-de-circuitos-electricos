function problema_1_18()
  % Problema 1.18 (Alexander y Sadiku, 3.ª ed., sección 1.6): potencia absorbida por cada elemento.
  % Figura 1.29: convención pasiva, p = v i, negativa si la corriente entra por el terminal -.
  I = 10;                                                   % A, la corriente del elemento 2
  P = [30*(-I), 10*I, 20*14, 8*(-4), 12*(-(0.4*I))];        % W, elementos 1 a 5
  printf('p1 = %.6g W\n', P(1));
  printf('p2 = %.6g W\n', P(2));
  printf('p3 = %.6g W\n', P(3));
  printf('p4 = %.6g W\n', P(4));
  printf('p5 = %.6g W\n', P(5));
end
