function problema_14_40()
  % Problema 14.40 (Alexander y Sadiku, 3.ª ed., sección 14.6): diseño de un resonante en paralelo de 86 a 90 kHz.
  % B = 2π(f2 − f1) = 1/RC, ω0 = √(ω1ω2), L = 1/(ω0²C) y Q = ω0/B, con R = 2 kΩ.
  f1 = 86e3;
  f2 = 90e3;
  R = 2e3;
  B = 2 * pi * (f2 - f1);
  C = 1 / (R * B);
  omega0 = sqrt(2 * pi * f1 * 2 * pi * f2);
  printf('C = %.6g F\n', C);
  printf('L = %.6g H\n', 1 / (omega0^2 * C));
  printf('f0 = %.6g Hz\n', omega0 / (2 * pi));
  printf('B = %.6g rad/s\n', B);
  printf('Q = %.6g\n', omega0 / B);
end
