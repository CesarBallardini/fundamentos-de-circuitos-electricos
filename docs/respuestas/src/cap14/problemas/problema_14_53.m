function problema_14_53()
  % Problema 14.53 (Alexander y Sadiku, 3.ª ed., sección 14.7): diseño de un pasabanda RLC en serie de 10 a 11 kHz.
  % ω0 = √(ω1ω2) = 1/√(LC), B = ω2 − ω1 = R/L, Q = ω0/B; esquinas en 10 y 11 kHz y C = 80 pF.
  omega1 = 2 * pi * 10e3;
  omega2 = 2 * pi * 11e3;
  C = 80e-12;
  omega0 = sqrt(omega1 * omega2);
  L = 1 / (omega0^2 * C);
  printf('R = %.6g Ω\n', (omega2 - omega1) * L);
  printf('L = %.6g H\n', L);
  printf('Q = %.6g\n', omega0 / (omega2 - omega1));
end
