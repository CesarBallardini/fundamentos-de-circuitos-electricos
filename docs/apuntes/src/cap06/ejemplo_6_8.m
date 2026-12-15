function ejemplo_6_8()
  % Ejemplo 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.4, pp. 228–229): tensión y energía de un inductor.
  % i = 10 t exp(-5t) A en 0.1 H: v = L di/dt = exp(-5t)(1 - 5t) V y w = L i^2/2 = 5 t^2 exp(-10t) J.
  % Respuesta del libro: v = e^(−5t)(1 − 5t) V y w = 5t²e^(−10t) J.
  L = 0.1;                                       % H
  v = @(t) L * (10 - 50 * t) .* exp(-5 * t);     % V, L di/dt
  t0 = fzero(v, [0.05 1]);
  printf('v(t) = %s V\n', '$e^{-5t}(1-5t)$');
  printf('w(t) = %s J\n', '$5t^2e^{-10t}$');
  printf('t con v = 0 = %.6g s\n', t0);
end
