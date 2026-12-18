function problema_14_34()
  % Problema 14.34 (Alexander y Sadiku, 3.ª ed., sección 14.6): L y C de un resonante en paralelo a 5.6 MHz.
  % L = R/(ω0Q) y C = Q/(ω0R) con R = 40 kΩ, Q = 80 y ω0 = 2π·5.6 MHz.
  R = 40e3;
  Q = 80;
  omega0 = 2 * pi * 5.6e6;
  printf('L = %.6g H\n', R / (omega0 * Q));
  printf('C = %.6g F\n', Q / (omega0 * R));
end
