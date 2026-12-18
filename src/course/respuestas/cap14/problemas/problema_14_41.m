function problema_14_41()
  % Problema 14.41 (Alexander y Sadiku, 3.ª ed., sección 14.6): RLC en paralelo con dos bobinas en serie.
  % RLC en paralelo con R = 25 kΩ, L = 5 + 10 mH y C = 20 µF; b) Cs en serie que deja C/2.
  R = 25e3;
  L = 5e-3 + 10e-3;
  C = 20e-6;
  omega0 = 1 / sqrt(L * C);
  C_total = C / 2;   % B = 1/RC se duplica
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Q = %.6g\n', omega0 * R * C);
  printf('B = %.6g rad/s\n', 1 / (R * C));
  printf('b) C en serie = %.6g F\n', 1 / (1 / C_total - 1 / C));
end
