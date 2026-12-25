function problema_de_practica_14_12()
  % Problema de práctica 14.12 (Alexander y Sadiku, 3.ª ed., sección 14.8, p. 647): un pasaaltas activo de ganancia 5.
  % Ri = 1/(2πfcCi) con Ci = 0.1 µF y fc = 2 kHz; Rf = 5Ri (figura 14.43).
  % Respuesta del libro: Ri = 800 Ω y Rf = 4 kΩ (redondeadas).
  Ci = 0.1e-6; fc = 2e3; ganancia = 5;
  Ri = 1 / (2 * pi * fc * Ci);
  Rf = ganancia * Ri;
  x = 1e6 / fc;
  printf('Ri = %.6g Ω\n', Ri);
  printf('Rf = %.6g kΩ\n', Rf / 1e3);
  printf('|H| en 1 MHz = %.6g\n', Rf / Ri * x / sqrt(1 + x^2));
  printf('fc = %.6g kHz\n', 1 / (2 * pi * Ri * Ci) / 1e3);
end
