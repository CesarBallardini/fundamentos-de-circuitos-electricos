function problema_12_49()
  % Problema 12.49 (Alexander y Sadiku, 3.ª ed., sección 12.7): ramas de 20 + j10 Ω en delta o en estrella.
  % P = 3 V^2 R/|Z|^2 con V = VL en delta y VL/sqrt(3) en estrella.
  z = 20 + 10j;
  printf('a) P delta = %.6g W\n', 3 * 220^2 * real(z) / abs(z)^2);
  printf('b) P estrella = %.6g W\n', 3 * (220 / sqrt(3))^2 * real(z) / abs(z)^2);
end
