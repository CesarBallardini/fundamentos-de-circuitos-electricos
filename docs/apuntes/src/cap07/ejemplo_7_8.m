function ejemplo_7_8()
  % Ejemplo 7.8 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 272): una señal por tramos con un escalón y una rampa.
  % Respuesta del libro: g(t) = 3 − 5u(t) + 2r(t − 1).
  u = @(t) double(t >= 0);   % escalón unitario
  r = @(t) t .* (t >= 0);    % rampa unitaria
  g = @(t) 3 - 5 * u(t) + 2 * r(t - 1);
  printf('g(t) = %s\n', '$3 - 5u(t) + 2r(t-1)$');
  printf('g(-1) = %.6g\n', g(-1));
  printf('g(0.5) = %.6g\n', g(0.5));
  printf('g(3) = %.6g\n', g(3));
end
