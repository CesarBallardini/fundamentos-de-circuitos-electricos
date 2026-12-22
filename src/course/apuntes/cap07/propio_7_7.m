function propio_7_7()
  % Ejemplo propio 7.7: la componente de cd de una corriente de cortocircuito.
  % 13.2 kV, 50 Hz, 10 kA eficaces, τ = 45 ms; falla en el cruce por cero de la tensión (α = 0).
  % Resultados de los apuntes: R = 0.0538 Ω, L = 2.42 mH, Im = 14.14 kA, θ = 85.95°, cd inicial 14.11 kA; pico de 25.52 kA a los 9.59 ms (κ = 1.804; IEC 1.813); cd a 50 ms 4.64 kA; i = 18.75, −10.39 y −12.58 kA a 50, 60 y 100 ms.
  f = 50; tau = 45e-3; w = 2 * pi * f;
  V_fase = 13.2e3 / sqrt(3);
  Z = V_fase / 10e3;
  X_R = w * tau;
  R = Z / sqrt(1 + X_R^2);
  Im = sqrt(2) * V_fase / Z;
  theta = atan(X_R);
  i = @(t) Im * (sin(w * t - theta) + sin(theta) * exp(-t / tau));
  di = @(t) Im * (w * cos(w * t - theta) - sin(theta) / tau * exp(-t / tau));
  t = linspace(1e-3, 11e-3, 10001);   % el primer medio ciclo después del cruce inicial
  [~, k] = max(i(t));
  t_pico = fzero(di, [t(k - 1), t(k + 1)]);
  pico = i(t_pico);
  printf('R = %.6g Ω\n', R);
  printf('L = %.6g mH\n', tau * R * 1e3);
  printf('Im = %.6g kA\n', Im / 1e3);
  printf('θ = %.6g °\n', theta * 180 / pi);
  printf('cd inicial = %.6g kA\n', Im * sin(theta) / 1e3);
  printf('i pico = %.6g kA\n', pico / 1e3);
  printf('t pico = %.6g ms\n', t_pico * 1e3);
  printf('κ = %.6g\n', pico / Im);
  printf('κ de la IEC 60909 = %.6g\n', 1.02 + 0.98 * exp(-3 / X_R));
  printf('cd a 50 ms = %.6g kA\n', Im * sin(theta) * exp(-50e-3 / tau) / 1e3);
  printf('i(50 ms) = %.6g kA\n', i(50e-3) / 1e3);
  printf('i(60 ms) = %.6g kA\n', i(60e-3) / 1e3);
  printf('i(100 ms) = %.6g kA\n', i(100e-3) / 1e3);
end
