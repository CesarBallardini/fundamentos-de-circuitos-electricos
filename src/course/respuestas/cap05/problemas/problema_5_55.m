function problema_5_55()
  % Problema 5.55 (Alexander y Sadiku, 3.ª ed., sección 5.8): tres etapas con 42 dB en total.
  % A^3/4 = 10^(42/20).
  A = (4 * 10 ^ (42 / 20)) ^ (1 / 3);   % A·A·(A/4) = 10^(42/20)
  printf('A1 = A2 = %.6g\n', A);
  printf('A3 = %.6g\n', A / 4);
  printf('A1 = A2 = %.6g dB\n', log10(A) * 20);
  printf('A3 = %.6g dB\n', log10(A / 4) * 20);
end
