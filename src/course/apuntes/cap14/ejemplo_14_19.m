function ejemplo_14_19()
  % Ejemplo 14.19 (Alexander y Sadiku, 3.ª ed., sección 14.12, p. 662): una red de separación para dos altavoces.
  % C = 1/(2πfcR1) y L = R2/(2πfc), con R1 = R2 = 6 Ω y fc = 2.5 kHz (figura 14.66).
  % Respuesta del libro: C = 10.61 µF y L = 382 µH.
  R1 = 6;
  R2 = 6;
  omega_c = 2 * pi * 2.5e3;
  printf('C = %.6g µF\n', 1 / (omega_c * R1) * 1e6);
  printf('L = %.6g µH\n', R2 / omega_c * 1e6);
  C = 1 / (omega_c * R1);
  L = R2 / omega_c;
  printf('fc del pasaaltas = %.6g kHz\n', 1 / (2 * pi * R1 * C) / 1e3);
  printf('fc del pasabajas = %.6g kHz\n', R2 / (2 * pi * L) / 1e3);
end
