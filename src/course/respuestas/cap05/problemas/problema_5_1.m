function problema_5_1()
  % Problema 5.1 (Alexander y Sadiku, 3.ª ed., sección 5.2): parámetros de un modelo de amplificador.
  % Ri y Ro se leen del modelo (figura 5.43); A en decibeles es 20 log10(A).
  Ri = 1.5e6; Ro = 60.0; A = 8e4;   % leídos del modelo de la figura 5.43
  printf('a) Ri = %.6g MΩ\n', Ri * 1e-6);
  printf('b) Ro = %.6g Ω\n', Ro);
  printf('c) A = %.6g dB\n', log10(A) * 20);
end
