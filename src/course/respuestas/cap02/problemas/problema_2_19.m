function problema_2_19()
  % Problema 2.19 (Alexander y Sadiku, 3.ª ed., sección 2.4): potencias de tres fuentes en una malla.
  % LTK en la malla de la figura 2.83; p = v i con la convención de fuente.
  I = (12 - 10 - 8) / 3;   % A
  printf('I = %.6g A\n', I);
  printf('p 3 Ω = %.6g W\n', 3 * I^2);
  printf('p sum. 12 V = %.6g W\n', 12 * I);
  printf('p sum. 10 V = %.6g W\n', -10 * I);
  printf('p sum. −8 V = %.6g W\n', -8 * I);
end
