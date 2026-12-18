function problema_13_40()
  % Problema 13.40 (Alexander y Sadiku, 3.ª ed., sección 13.5): potencia entregada a través de un transformador ideal.
  % Reflejada 200/n^2 = 8 ohm; P = |I1|^2 8/2 (pico).
  n = 5;
  I1 = 10 / (100 + 200 / n^2);   % pico
  printf('P = %.6g W\n', 0.5 * I1^2 * 200 / n^2);
end
