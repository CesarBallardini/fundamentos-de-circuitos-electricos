function problema_7_50()
  % Problema 7.50 (Alexander y Sadiku, 3.ª ed., sección 7.5): corriente de un resistor al conectar una fuente.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  R1 = 1e3; R2 = 1e3; R3 = 2e3; C = 0.25e-3; Is = 30e-3;
  ix0 = Is * R2 / (R1 + R2);
  ix_inf = Is * (R2 + R3) / (R1 + R2 + R3);
  tau = C * par([R3, R1 + R2]);
  printf('τ = %.6g s\n', tau);
  printf('ix(0+) = %.6g mA\n', ix0 * 1e3);
  printf('ix(∞) = %.6g mA\n', ix_inf * 1e3);
  printf('ix(t) = %s mA\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', ix_inf * 1e3, (ix_inf - ix0) * 1e3, 1 / tau));
end
