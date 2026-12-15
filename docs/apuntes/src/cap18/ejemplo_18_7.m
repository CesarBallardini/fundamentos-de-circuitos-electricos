function ejemplo_18_7()
  % Ejemplo 18.7 (Alexander y Sadiku, 3.ª ed., sección 18.4, p. 830): un RC con entrada exponencial.
  % Figura 18.18: vi = 2e^(−3t)u(t) V, 2 Ω en serie y 1 F; vo es la tensión del capacitor.
  % Vo(s) = 1/((s + 3)(s + 0.5)); residuos en −0.5 y −3.
  % Respuesta del libro: vo(t) = 0.4(e^(−0.5t) − e^(−3t))u(t) V.
  p1 = -0.5; p2 = -3;     % polos de Vo(s) = 1/((s + 3)(s + 0.5))
  k1 = 1 / (p1 - p2);     % residuo en −0.5
  k2 = 1 / (p2 - p1);     % residuo en −3
  vo = @(t) k1 * exp(p1 * t) + k2 * exp(p2 * t);
  t_max = log(p2 / p1) / (p1 - p2);   % donde vo' = 0
  printf('residuo en s = −0.5 = %.6g\n', k1);
  printf('residuo en s = −3 = %.6g\n', k2);
  printf('vo(t) = %s V\n', sprintf('%.6g(e^(−0.5t) − e^(−3t)) u(t)', k1));
  printf('vo(1 s) = %.6g V\n', vo(1));
  printf('t del máximo = %.6g s\n', t_max);
  printf('vo máx = %.6g V\n', vo(t_max));
end
