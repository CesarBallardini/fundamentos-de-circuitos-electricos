function ejemplo_7_7()
  % Ejemplo 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.4, pp. 270–272): un diente de sierra con rampas y escalones.
  % Respuesta del libro: v(t) = 5r(t) − 5r(t − 2) − 10u(t − 2).
  u = @(t) double(t >= 0);   % escalón unitario
  r = @(t) t .* (t >= 0);    % rampa unitaria
  m = 5; T = 2;   % pendiente [V/s] y duración [s]
  v = @(t) m * r(t) - m * r(t - T) - m * T * u(t - T);
  printf('v(t) = %s V\n', sprintf('$%gr(t) - %gr(t-%g) - %gu(t-%g)$', m, m, T, m * T, T));
  printf('v(1) = %.6g V\n', v(1));
  printf('v(3) = %.6g V\n', v(3));
end
