function problema_de_practica_14_10()
  % Problema de práctica 14.10 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 641): clasificar un filtro y su corte.
  % H = (R2/(R1 + R2))·jω/(jω + ωc), ωc = R1R2/((R1 + R2)L) (figura 14.40).
  % Respuesta del libro: pasaaltas, ωc = 25 krad/s.
  R1 = 100; R2 = 100; L = 2e-3;
  printf('H(0) = %.6g\n', 0);
  printf('H(∞) = %.6g\n', R2 / (R1 + R2));
  printf('ωc = %.6g krad/s\n', R1 * R2 / ((R1 + R2) * L) / 1e3);
end
