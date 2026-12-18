function ejemplo_7_6()
  % Ejemplo 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 269): un pulso escrito con escalones y su derivada.
  % Respuesta del libro: v(t) = 10[u(t − 2) − u(t − 5)] y dv/dt = 10[δ(t − 2) − δ(t − 5)].
  u = @(t) double(t >= 0);   % escalón unitario
  r = @(t) t .* (t >= 0);    % rampa unitaria
  A = 10; t1 = 2; t2 = 5;   % altura [V], subida y bajada [s]
  v = @(t) A * (u(t - t1) - u(t - t2));
  printf('v(t) = %s V\n', sprintf('$%g[u(t-%g) - u(t-%g)]$', A, t1, t2));
  printf('dv/dt = %s V/s\n', sprintf('$%g[\\delta(t-%g) - \\delta(t-%g)]$', A, t1, t2));
  printf('v(3.5) = %.6g V\n', v(3.5));
  printf('v(6) = %.6g V\n', v(6));
end
