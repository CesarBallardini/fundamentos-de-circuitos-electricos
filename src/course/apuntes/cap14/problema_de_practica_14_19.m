function problema_de_practica_14_19()
  % Problema de práctica 14.19 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 663): una red de separación de 8 Ω.
  % ωc = 1/(R1C) con R1 = 8 Ω y C = 10 µF; L = R2/ωc (figura 14.66).
  % Respuesta del libro: L = 0.64 mH, fc = 1.989 kHz.
  R1 = 8; R2 = 8; C = 10e-6;
  omega_c = 1 / (R1 * C);
  L = R2 / omega_c;
  printf('L = %.6g mH\n', L * 1e3);
  printf('fc = %.6g kHz\n', omega_c / (2 * pi) / 1e3);
  printf('fc del pasabajas = %.6g kHz\n', R2 / (2 * pi * L) / 1e3);
end
