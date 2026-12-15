function problema_14_30()
  % Problema 14.30 (Alexander y Sadiku, 3.ª ed., sección 14.5): bobina con pérdidas en resonancia a 15 kHz.
  % C = 1/(ω0²L), I = V/R y Q = ω0L/R con L = 10 mH, R = 20 Ω, V = 120 V y ω0 = 2π·15 kHz.
  L = 0.01;
  R = 20;
  V = 120;
  omega0 = 2 * pi * 15e3;
  printf('C = %.6g F\n', 1 / (omega0^2 * L));
  printf('I = %.6g A eficaces\n', V / R);
  printf('Q = %.6g\n', omega0 * L / R);
end
